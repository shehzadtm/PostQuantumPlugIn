using System.Security.Cryptography;
using System.Text;
string actual = Convert.ToHexString(SHA256.HashData(Encoding.UTF8.GetBytes("abc"))).ToLowerInvariant();
if (actual != "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad") throw new Exception(actual);
Console.WriteLine("C# SHA-256 control passed");
