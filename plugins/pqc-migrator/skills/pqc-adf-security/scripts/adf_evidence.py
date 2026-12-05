#!/usr/bin/env python3
"""Collect structural ADF review evidence; this is NOT an authorization verifier."""
import argparse, hashlib, json, re
from collections import Counter
from pathlib import Path
from lxml import etree as E

XML_EXT={'.xml','.cpx','.jspx','.jsff','.jpr','.jws','.xhtml','.wsdl','.xcfg','.jpx','.xsd','.xsl','.bpel','.mplan','.jca','.componenttype','.config','.os_xml','.table','.trigger','.package','.package_body','.sequence'}
SAFE_CONTEXT={
 'oracle.adf.view.rich.automation.ENABLED':{'true','false','full','off'},
 'oracle.adf.view.rich.security.FRAME_BUSTING':{'always','never','differentDomain','whitelist'},
 'org.apache.myfaces.trinidad.resource.DEBUG':{'true','false'},
 'oracle.adf.view.rich.CHECK_FILE_MODIFICATION':{'true','false'},
 'oracle.adf.view.rich.ASSERT_ENABLED':{'true','false','on','off'},
 'javax.faces.STATE_SAVING_METHOD':{'client','server'}
}
SKIP={'.git','node_modules','pqc-audit','test-output','__pycache__'}
SAFE_ATTR={'id','Name','name','path','usageId','DataControl','Binds','MethodName','Action','IterBinding','BeanClass','BindingClass','ComponentClass','DefName','ViewObjectName','Entity','FullName','Package','Scope','Type','DataType'}
TAGS={'task-flow-definition','view','page','pageDefinition','pageMap','pageDefinitionUsages','dataControlUsages','iterator','methodAction','action','method-call','method','invokeAction','AppModule','ViewObject','Entity','ViewUsage','EntityUsage','ViewCriteria','Variable','SQLQuery','Where','login-config','auth-method','security-constraint','web-resource-collection','url-pattern','auth-constraint','role-name','transport-guarantee','session-config','cookie-config','form-login-page','filter-class','servlet-class','data-control','method-permission'}
JAVA_MARKERS={'permission-check':r'\b(?:checkPermission|hasPermission|isUserInRole|isAuthenticated)\s*\(', 'authentication':r'\b(?:Authentication\.login|ServletAuthentication\.|SecurityContextHolder|request\.login)', 'jdbc-operation':r'\b(?:prepareStatement|executeQuery|executeUpdate)\s*\(', 'crypto-call':r'\b(?:Cipher|Signature|MessageDigest|KeyPairGenerator|KeyAgreement|SSLContext)\.getInstance\s*\(', 'oracle-crypto-api':r'\b(?:oracle\.security\.crypto|AlgID\.)', 'credential-store':r'\b(?:CredentialStore|KeyStore|PasswordCredential)\b'}

def local(e): return E.QName(e).localname if isinstance(e.tag,str) else ''
def child(e,name):
    for c in e:
        if local(c)==name: return (c.text or '').strip()
    return ''
def loc(tree,e,rel): return {'file':rel,'line':e.sourceline,'element':tree.getpath(e)}
def collect(root):
    root=Path(root).resolve(); records=[];grants=[];roles=[];issues=[];counts=Counter(); scanned=0;dtds=[]
    for p in sorted(root.rglob('*')):
        if any(x in SKIP for x in p.relative_to(root).parts):continue
        if p.is_symlink() or not p.resolve().is_relative_to(root):
            issues.append({'file':p.relative_to(root).as_posix(),'reason':'symlink or external path not read'});continue
        if not p.is_file():continue
        rel=p.relative_to(root).as_posix();counts[p.suffix.lower() or '(none)']+=1
        if p.suffix.lower() not in XML_EXT|{'.java','.sql'}:continue
        if p.stat().st_size>2_000_000:
            issues.append({'file':rel,'reason':'over 2 MB evidence limit'});continue
        raw=p.read_bytes();scanned+=1
        if p.suffix.lower()=='.sql':
            sql=raw.decode('utf-8',errors='replace')
            # Candidate extraction only; preserve line numbers while skipping ordinary comments.
            sql=re.sub(r'/\*.*?\*/|--[^\n]*',lambda m:'\n'*m[0].count('\n'),sql,flags=re.S)
            for match in re.finditer(r"LANGUAGE\s+JAVA\s+NAME\s+'([A-Za-z_$][A-Za-z0-9_$./]*)\s*\(",sql,re.I):
                records.append({'file':rel,'line':sql.count('\n',0,match.start())+1,'kind':'sql-java-call-spec','java_target':match[1],'interpretation':'candidate SQL to Java boundary; grants, resolution and runtime unverified'})
            continue
        if p.suffix.lower()=='.java':
            for line,text in enumerate(raw.decode('utf-8',errors='replace').splitlines(),1):
                if text.lstrip().startswith(('//','*','/*')):continue
                for kind,pat in JAVA_MARKERS.items():
                    if re.search(pat,text):records.append({'file':rel,'line':line,'kind':kind,'interpretation':'candidate call site; reachability and enforcement unverified'})
            continue
        parser=E.XMLParser(resolve_entities=False,load_dtd=False,no_network=True,recover=False,huge_tree=False)
        try:
            node=E.fromstring(raw,parser);tree=node.getroottree()
            if tree.docinfo.doctype:
                dtds.append(rel)
            if any(isinstance(e,E._Entity) for e in node.iter()) or b'<!ENTITY' in raw:
                issues.append({'file':rel,'reason':'entity declarations/references not analyzed; no external resources loaded'});continue
        except E.XMLSyntaxError as ex:
            issues.append({'file':rel,'line':ex.position[0],'reason':'XML parse error; no complete structural analysis'});continue
        for e in node.iter():
            tag=local(e)
            if tag=='context-param':
                name=child(e,'param-name');value=child(e,'param-value')
                if name in SAFE_CONTEXT:
                    item={**loc(tree,e,rel),'kind':'adf-context-param','name':name,'interpretation':'source configuration; deployed value and security effect need verification'}
                    if value.lower() in {v.lower() for v in SAFE_CONTEXT[name]}:item['value']=value
                    else:item['value_redacted']=True
                    records.append(item)
                elif name=='oracle.adf.view.ALLOWED_ORIGINS':
                    records.append({**loc(tree,e,rel),'kind':'adf-context-param','name':name,'value_redacted':True,'interpretation':'origin policy present; inspect approved origins without exporting credentials'})
            if tag in TAGS:
                item={**loc(tree,e,rel),'kind':tag,'attributes':{k:v for k,v in e.attrib.items() if E.QName(k).localname in SAFE_ATTR}}
                if tag in {'method','auth-method','url-pattern','role-name','transport-guarantee','filter-class','servlet-class','form-login-page'}:item['value']=(e.text or '').strip()
                if tag in {'SQLQuery','Where'}:item['bind_names']=sorted(set(re.findall(r':([A-Za-z][A-Za-z0-9_]*)',''.join(e.itertext()))))
                records.append(item)
            if tag=='app-role':
                members=[{'name':child(c,'name'),'class':child(c,'class')} for c in e.iter() if local(c)=='member']
                roles.append({**loc(tree,e,rel),'name':child(e,'name'),'members':members})
            if tag=='grant':
                principals=[{'name':child(c,'name'),'class':child(c,'class')} for c in e.iter() if local(c)=='principal']
                for perm in e.iter():
                    if local(perm)=='permission':grants.append({**loc(tree,perm,rel),'principals':principals,'permission_class':child(perm,'class'),'resource':child(perm,'name'),'operation':child(perm,'actions'),'status':'runtime verification needed'})
    return {'schema_version':1,'root':str(root),'purpose':'structural review evidence, not a vulnerability verdict','parsed_candidate_files':scanned,'extension_counts':dict(counts),'external_dtd_not_loaded':dtds,'coverage_issues':issues,'application_roles':roles,'policy_grants':grants,'records':records,'limits':['No runtime enforcement or whole-program data flow established','SQL call specifications are lexical candidates, not a full SQL parser or effective grant check','Context parameters are allowlisted evidence, not deployed configuration validation','No identity passwords, credential elements or source snippets exported','Java call sites are lexical candidates and can include multiline comment text','SQL bind presence does not prove owner/tenant scope','Separate sparse-checkout and archive coverage must be recorded by caller']}

CATEGORIES={'cryptography-pqc','security','other-practices'}
STATUSES={'confirmed in source','runtime verification needed','insufficient evidence'}
def validate_findings(data,root):
    """Require reviewable evidence and corrections without inventing missing checks."""
    root=Path(root).resolve();errors=[]
    required=['source_repository','source_revision','id','category','severity','severity_basis','status','role','resource','operation','entry_point','server_check','data_access','impact','correction','justification','references','validation','rollback','fix_status','evidence']
    if not isinstance(data,list):return ['findings must be an array']
    for n,f in enumerate(data):
        prefix=f'finding {n+1}'
        if not isinstance(f,dict):
            errors.append(f'{prefix}: finding must be an object');continue
        if not re.fullmatch(r'[0-9a-f]{40}',str(f.get('source_revision',''))):errors.append(f'{prefix}: pinned 40-character source revision required')
        if not str(f.get('source_repository','')).startswith('https://'):errors.append(f'{prefix}: source repository HTTPS URL required')
        for k in required:
            if k not in f or f[k] in ('',None,[]):errors.append(f'{prefix}: missing {k}')
        if f.get('severity') not in {'Critical','Serious','Medium','Low'}:errors.append(f'{prefix}: invalid severity')
        if f.get('category') not in CATEGORIES:errors.append(f'{prefix}: invalid category')
        if f.get('status') not in STATUSES:errors.append(f'{prefix}: invalid evidence status')
        if f.get('fix_status') not in {'proposed','applied and tested','blocked','not applicable'}:errors.append(f'{prefix}: invalid fix status')
        for ev in f.get('evidence',[]):
            p=root/ev.get('file','')
            if not p.resolve().is_relative_to(root) or p.is_symlink() or not p.is_file():errors.append(f'{prefix}: invalid evidence file');continue
            if ev.get('kind')=='binary':
                if ev.get('sha256')!=hashlib.sha256(p.read_bytes()).hexdigest():errors.append(f'{prefix}: invalid binary hash')
                if 'line' in ev:errors.append(f'{prefix}: binary evidence has no line')
            else:
                line=ev.get('line');total=len(p.read_bytes().splitlines())
                if type(line) is not int or not 1<=line<=total:errors.append(f'{prefix}: line outside source')
        for ref in f.get('references',[]):
            if not isinstance(ref,dict) or not ref.get('url','').startswith('https://') or not ref.get('version') or not ref.get('section'):errors.append(f'{prefix}: reference needs HTTPS URL, version and section/requirement')
    return errors

def main():
    ap=argparse.ArgumentParser();ap.add_argument('root',type=Path);ap.add_argument('--output',type=Path);ap.add_argument('--validate-findings',type=Path);a=ap.parse_args()
    if a.validate_findings:
        errors=validate_findings(json.loads(a.validate_findings.read_text(encoding='utf-8-sig')),a.root)
        print(json.dumps({'valid':not errors,'errors':errors}));return 1 if errors else 0
    if not a.output:ap.error('--output required for collection')
    if a.output.resolve().is_relative_to(a.root.resolve()):ap.error('output must be outside source root')
    data=collect(a.root);a.output.parent.mkdir(parents=True,exist_ok=True)
    with a.output.open('x',encoding='utf-8') as f:json.dump(data,f,indent=2)
    print(json.dumps({'records':len(data['records']),'grants':len(data['policy_grants']),'roles':len(data['application_roles']),'coverage_issues':len(data['coverage_issues'])}))
    return 0
if __name__=='__main__':raise SystemExit(main())