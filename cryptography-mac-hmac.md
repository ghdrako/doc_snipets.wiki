**Message authentication codes (MACs)**, also known as **authentication tags**. MACs are used in popular secure network protocols, such as TLS, SSH, and IPsec in order to establish both the integrity and authenticity of the transmitted data. They are also used in proprietary network protocols, for example, in financial software, for the same purpose.Another application of MAC is as the basis of some key derivation functions, such as PBKDF2.

A MAC is a short array of bits, for example, 256 bits, that authenticates a message. Message authentication means that the receiver of the message can verify that the message is coming from the stated sender and has not been changed during the transfer. In order to generate a MAC, the sender needs a message and a secret key. In order to verify the MAC, the receiver requires the message and the same secret key. A MAC is produced by a MAC function. The difference between a MAC and a message digest is that a message digest is not protected against forgery; however, a MAC does have such protection.

 If both the message and its
digest are transmitted over an unprotected network, an
attacker can change the message and recalculate its digest so
that the changed digest will match the changed message. On
the other hand, if a message is transmitted with its MAC, an
attacker cannot recalculate the MAC for the changed message
in the same way. This is because they do not possess the
secret key. Therefore, it is widely agreed that message digests
only provide message integrity, but MACs provide both
integrity and authenticity.


MACs are different from digital signatures.
Digital signatures use asymmetric cryptography so that the
signer and the verifier of the signature use different keys of
the same keypair. Only the signer can produce the signature
because only they possess the private key. Hence, digital
signatures provide non-repudiation, meaning that the signer
cannot deny that they possessed information that they signed.
When using MACs, both the sender and the receiver use the
same secret key. Therefore, both the sender and the receiver
can generate a MAC for any information that they possess,
and it is difficult for a third party to determine which of them
has generated the MAC. Hence, MACs, unlike digital
signatures, do not provide non-repudiation.

