-- LANGUAGE JAVA NAME 'ignored.Comment.fake() return void';
/* LANGUAGE JAVA NAME 'ignored.Block.fake() return void'; */
CREATE FUNCTION sign_value RETURN VARCHAR2 AS
LANGUAGE JAVA NAME 'example.CryptoBridge.sign() return java.lang.String';
