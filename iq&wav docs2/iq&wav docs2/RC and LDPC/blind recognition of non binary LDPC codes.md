

<!-- Start of picture text -->
Digital Communications Communications<br>— and Networks<br>: SAS a<br>- 2<br><!-- End of picture text -->

Digital Communications Communications — and Networks : SAS a - 2 ~~a~~ Check for © © 0) 0) Ea 



CHINESE ROOTS GLOBAL IMPACT 

~~a~~ 

_M. Jiang, D. Huan, S. Liu et al._ 



<!-- Start of picture text -->
Digital Communications and Networks 12 (2026) 836–844<br><!-- End of picture text -->

method in [8] uses Gaussian Column Elimination (GCE) to obtain the parity-check matrix, and then deletes the codewords that do not satisfy the current PCM, thereby reserving the correct codewords. Note that if there are enough error-free codewords in the bit sequences used for blind recognition, it is easy to derive the PCM used by the transmitter. Finally, the row transformations of the derived PCM are further carried out [8] to meet the low-density feature of PCM of LDPC codes. However, this method is only applicable when the raw Bit Error Rate (BER) of the received signals is less than 10<sup>−4</sup> . To improve the fault tolerance of the algorithm, the work in [9] and [10] both introduce an iterative decoding step with the sparse PCMs derived from GCE, which greatly improves the fault tolerance for achieving a raw BER at 10<sup>−3</sup> . The authors of [11] has partially optimized the GCE and the sparsification algorithms for PCMs in [10], and the work in [12] further improves GCE based on [11]. 

There are also some studies about the open-set recognition of LDPC codes using other methods without GCE. In [13], the authors searched for small weight vectors one by one in the dual space of the received code vector space as the target sparse check vector for recognition and achieved good recognition performance. However, under the error condition, this method needs to know the maximum weight of the vector to be obtained and the error probability of the binary symmetric channel in advance, which is not appropriate for blind recognition. Besides, Qian et al. [14] carried out a two-step screening by solving a linear error equation over Galois Field ( _𝐺𝐹_ (2)) to obtain possible parity-check equations. However, this method has only been proven to have excellent performance for very short LDPC codes, and it needs to know the basis matrix parameters when it is applied to the Quasi-Cyclic Low-Density Parity-Check (QC-LDPC) codes, which leads to certain limitations. In [15], the authors applied Ant Colony Optimization (ACO) algorithm to non-binary LDPC codes over Additive White Gaussian Noise (AWGN) channels. However, the methods in [8–14] only considered the blind recognition of LDPC codes over _𝐺𝐹_ (2) and did not mention the openset blind recognition methods for the non-binary LDPC codes. This paper proposes an open-set blind recognition method for the non-binary LDPC codes based on Gauss-Jordan Column Elimination (GJCE) and also provides a method for identifying primitive polynomials. The method in [15] primarily targets very short codes and low-order Galois fields, with the tested LDPC codes limited to a maximum Galois field of order 16 and a maximum code length of 45. For moderate to long codes, its scalability remains uncertain due to excessively long simulation cycles. In contrast, the LDPC codes tested in this paper achieve a maximum Galois field of order 256 and a maximum code length of 160 within limited complexity. 

In this paper, we extend the existing open-set blind recognition methods of binary LDPC codes to the non-binary ones [16]. Our proposed method is applicable to the non-binary LDPC codes with various parameters, and can recognize the encoder given the code length, the number of elements in the Galois field, and the synchronization position. These parameters can be identified by the existing efficient methods [17–19] and will not be repeated in this paper. The contributions of this paper are summarized as follows: 

- The encoding of LDPC codes is defined by the Parity-Check Matrix (PCM). Each row of the PCM corresponds to a parity-check equation in the encoder, and these equations determine the structure of the code. Identifying the PCM means we can uncover these paritycheck equations, thereby revealing the structure of the code. We give the reason why symbol-level blind recognition can obtain a non-binary PCM. The vectors in the matrix formed by the received signals have different statistical properties after being transformed, and the positions of the check vectors can be inferred according to the different statistical properties. In addition, the primitive polynomials can also be identified by using this characteristic. 

- This paper extends the GCE method previously used in blind recognition. To make full use of the received signals with the least errors, we sort the signals according to their magnitude in the demodulation stage, optimize the row transformation in the traditional GCE, 







**Fig. 1.** Proposed non-binary LDPC blind recognition system model. 

and propose the GJCE algorithm, which is suitable for the blind recognition of non-binary LDPC codes. 

- To achieve higher error tolerance than that of the bit-level blind recognition, we use symbol-level operations instead. To fully exploit the potential benefits of GJCE, we propose a two-level iterative approach including GJCE and decoding. 

The rest of this paper is organized as follows. Section 2 describes the encoding and blind recognition problems of non-binary LDPC codes. Section 3 details the principle and steps of the blind recognition method for the non-binary LDPC codes. Section 4 presents the simulation results and Section 5 draws the conclusions. 

# **2. Problem statement** 

Similar to the binary ones, the non-binary LDPC codes are still defined by the sparse PCMs or the generator matrices, but their elements belong to the Galois Field ( _𝐺𝐹_ ( _𝑞_ )) of order _𝑞_ greater than 2. For a non-binary LDPC code of length _𝑁_ defined in _𝐺𝐹_ ( _𝑞_ ) with _𝑞_ = 2<sup>_𝑝_</sup> , we have a generator matrix **𝐆** with _𝐾_ rows and _𝑁_ columns. Denote **_𝒎_** _𝑖_ =<sup>(</sup> _𝑚𝑖,_ 1 _,𝑚𝑖,_ 2 _,_ … _,𝑚𝑖,𝐾_ )1× _𝐾_<sup>_,𝑚𝑖,𝑗_∈</sup><sup>_𝐺𝐹_(</sup><sup>_𝑞_) asthe</sup><sup>_i_-thinputmessagese-</sup> quence, where _𝐾_ is the length of the sequence. Then, we can get the encoded codeword 



where _𝐿_ is the number of sequences. 

We denote the PCM as **𝐇** with _𝑅_ rows and _𝑁_ columns, and its elements belong to _𝐺𝐹_ ( _𝑞_ ), and **_𝒉_** _𝑗_ = ( _ℎ𝑗,_ 1 _,_ … _,ℎ𝑗,𝑁_ )1× _𝑁_<sup>representsthe</sup><sup>_j_-th</sup> row of matrix **𝐇** , named as the _𝑗_ -th parity-check vector. Under the assumption that the synchronization position, _𝐺𝐹_ ( _𝑞_ ) and the code length _𝑁_ are known, the work that needs to be done in the open-set blind recognition is to recognize the primitive polynomial, and to iteratively use the received signals to recognize the valid parity-check vectors of the non-binary LDPC code, and finally combine all the vectors to reconstruct the original PCM. 

The system model used in this paper is shown in Fig. 1. At the transmitter, all the codewords form a non-binary matrix, where all the nonbinary symbols are mapped to the binary bits and modulated by Binary Phase Shift Keying (BPSK). Then, the modulated signals are transmitted through an Additive White Gaussian Noise (AWGN) channel and intercepted by the secondary transmitter. We assume that all the received signals are collected. Subsequently, these baseband signals are passed to the BPSK demodulator and arranged in _𝐿_ rows with length _𝑁_ according to the specific reliability metrics to form a matrix of the received signals. In the next step, all the demodulated signals are mapped to the non-binary symbols by hard decisions for symbol-level blind recognition, and the recognition results are obtained after iterative processing. 

837 

_M. Jiang, D. Huan, S. Liu et al._ 

_Digital Communications and Networks 12 (2026) 836–844_ 

# **3. Symbol-level blind recognition** 

Using _𝐿_ encoded codewords **_𝒄_** _𝑖_ to form the codeword matrix **𝐂** , we have 



**Definition 1.** For 0 ≤ _𝑘< 𝑛_ , let 𝕍 _𝑛_ be a vector space over _𝐺𝐹_ ( _𝑞_ ) of dimension _𝑛_ , and let 𝕎 be a subspace of 𝕍 _𝑛_ of dimension _𝑘_ . The dual space of 𝕎 is defined in [20] as 



**Theorem 1.** _For any_ 0 ≤ _𝑘_ ≤ _𝑛, let_ 𝕎 _be a subspace of_ 𝕍 _𝑛 of dimension 𝑘. Then the dimension of the dual space_ 𝕎<sup>⟂</sup> _is 𝑛_ − _𝑘 [20]._ 

The dimension of the vector space formed by _𝐾_ vectors of the generator matrix **𝐆** as the basis is _𝐾_ . After **𝐆** is multiplied by a sufficiently large number of message sequences, the dimension of the vector space ℂ formed by the codeword matrix **𝐂** is still _𝐾_ . According to Eq. (2) and Definition 1, **_𝒉_** _𝑗_ belongs to ℂ<sup>⟂</sup> , and since the rows of **𝐇** are linearly independent, they can become a complete set of basis vectors of ℂ<sup>⟂</sup> . Exactly corresponding to Theorem 1, the dimension of ℂ<sup>⟂</sup> is _𝑁_ − _𝐾_ , which is the number of parity-check vectors in **𝐇** . 

For ease of illustration, assuming that in the case of error-free transmission, when enough codewords (which can be saved as codeword matrix **𝐕** ) are received at the receiver, **𝐕** has rank _𝐾_ due to a sufficiently large number of messages, therefore, a matrix **𝐔** can be obtained by Gauss-Jordan Elimination (GJE) [21] on the columns of **𝐕** : 



where **𝐈** _𝐾_ × _𝐾_ is an identity matrix, **𝐀** ( _𝐿_ − _𝐾_ )× _𝐾_ is a dense matrix with _𝐿_ − _𝐾_ rows and _𝐾_ columns, and **𝟎** _𝐾_ ×( _𝑁_ − _𝐾_ ) and **𝟎** ( _𝐿_ − _𝐾_ )×( _𝑁_ − _𝐾_ ) are zero matrices. Since matrix column transformation is equivalent to right multiplication of a square matrix whose dimension is the number of columns of the original matrix, GJE in Eq. (4) can be viewed as a square matrix **𝐓** right-multiplying **𝐕** . Thus Eq. (4) becomes 







If we use **_𝒙_** to represent a column vector of **𝐓** , then **_𝒙_** in **𝐁** belongs to ℂ, and **_𝒙_** in **𝐗** belongs to ℂ<sup>⟂</sup> , which means that **𝐁** is a message matrix, and **𝐗** is a transposed PCM. To obtain the parity-check vectors, we need to concatenate an identity matrix **𝐈** _𝑂_ under **𝐕** and perform GJE on the columns of the new matrix, which is expressed as 



The above discussion is the case of error-free transmission, but in practice, the received signals are inevitably affected by noise. Therefore, the matrix **𝐕** obtained by the receiver after making a hard decision is not the codeword matrix **𝐂** , but a matrix **𝐕** with errors. In this case, the zero matrix on the right side of **𝐀** in Eq. (7) becomes a matrix with a small number of non-zero elements. To distinguish between **_𝒙_** ∈ ℂ<sup>⟂</sup> and **_𝒙_** ∉ ℂ<sup>⟂</sup> in **𝐓** , we derive different properties of column vectors for the product of **𝐕** and **𝐓** below. 

Firstly, let **_𝒗_**<sup>′</sup> denote a row vector of **𝐕** , _𝑃𝑒_ the BER of the received signals, _𝛼_ the primitive element in _𝐺𝐹_ ( _𝑞_ ), and _𝑤_ ( **_𝒙_** ) the number of non-zero symbols in **_𝒙_** . Besides, the probability that multiple bit errors make the 

parity-check result still be zero is _𝑃𝑐_ , which is a small number. Assuming that the error probability of each bit is independent, the probability of **_𝒗_**<sup>′</sup> ⋅ **_𝒙_**<sup>_𝑇_</sup> = 0 under the condition of **_𝒙_** ∈ ℂ<sup>⟂</sup> can be expressed as _𝑃_<sup>(</sup> **_𝒗_**<sup>′</sup> ⋅ **_𝒙_**<sup>_𝑇_</sup> = 0 ∣ **_𝒙_** ∈ ℂ<sup>⟂)</sup> = _𝑃𝑐_ + (1 − _𝑃𝑒_ )<sup>_𝑤_(</sup><sup>**_𝒙_**)⋅</sup><sup>_𝑝_</sup> (8) 

The second term in Eq. (8) is the probability that all bits are correct. Then, the probability of **_𝒗_**<sup>′</sup> ⋅ **_𝒙_**<sup>_𝑇_</sup> = _𝛼_<sup>_𝑖_</sup> under the condition of **_𝒙_** ∈ ℂ<sup>⟂</sup> can be expressed as 





and the probability of **_𝒗_**<sup>′</sup> ⋅ **_𝒙_**<sup>_𝑇_</sup> = _𝛼_<sup>_𝑖_</sup> can be expressed as 



Hence, in the case of **_𝒙_** ∈ ℂ<sup>⟂</sup> , **_𝒗_**<sup>′</sup> ⋅ **_𝒙_**<sup>_𝑇_</sup> follows a discrete uniform distribution with the probability in Eq. (8) and Eq. (9). Similarly, in the case of **_𝒙_** ∉ ℂ<sup>⟂</sup> , **_𝒗_**<sup>′</sup> ⋅ **_𝒙_**<sup>_𝑇_</sup> follows a discrete uniform distribution with the probability in Eq. (10) and Eq. (11). 

Secondly, it is worth noting that the matrix **𝐔** is denoted by _𝑁_ col- _𝑇_ umn vectors, i.e., **𝐔** = ( **_𝒖_** 1 _,_ **_𝒖_** 2 _,_ … _,_ **_𝒖_** _𝑁_ ), where **_𝒖_** _𝑗_ = ( _𝑢_ 1 _,𝑗 ,𝑢_ 2 _,𝑗 ,_ … _,𝑢𝐿,𝑗_ ) represents the _𝑗_ -th column. We sum the last _𝐿_ − _𝑁_ rows of matrix **𝐔** as 





In Eq. (13), _𝑤𝑗_ is actually the sum of _𝐿_ − _𝑁_ products ( **_𝒗_**<sup>′</sup> ⋅ **_𝒙_**<sup>_𝑇_</sup> ). For convenience of notation, we denote _𝑃_ ( **_𝒗_**<sup>′</sup> ⋅ **_𝒙_**<sup>_𝑇_</sup> = _𝛼_<sup>_𝑖_</sup> ∣ **_𝒙_** ∈ ℂ<sup>⟂)</sup> as _𝑃_ 1, _𝑃_<sup>(</sup> **_𝒗_**<sup>′</sup> ⋅ **_𝒙_**<sup>_𝑇_</sup> = 0 ∣ **_𝒙_** ∈ ℂ<sup>⟂)</sup> as _𝑃_ 1<sup>′,</sup><sup>_𝑃_(</sup><sup>**_𝒗_**′ ⋅</sup><sup>**_𝒙_**</sup><sup>_𝑇_=</sup><sup>_𝛼𝑖_∣</sup><sup>**_𝒙_**∉ℂ⟂)</sup> as _𝑃_ 2, and _𝑃_<sup>(</sup> **_𝒗_**<sup>′</sup> ⋅ **_𝒙_**<sup>_𝑇_</sup> = 0 ∣ **_𝒙_** ∉ ℂ<sup>⟂)</sup> as _𝑃_ 2<sup>′.Notethat</sup><sup>_𝑃_2 =</sup><sup>_𝑃_</sup> 2<sup>′.Therefore,when</sup><sup>**_𝒙_**∈</sup> ℂ<sup>⟂</sup> , the expectation of _𝑤𝑗_ can be calculated as _𝐸_ ( _𝑤𝑗_ ∣ **_𝒙_** ∈ ℂ<sup>⟂</sup> ) _𝑞_ −2 =( _𝐿_ − _𝑁_ )( _𝑃_ 1 ∑ | _𝛼_<sup>_𝑖_</sup> | + _𝑃_ 1<sup>′⋅0)</sup> (14) _𝑖_ =0 =<sup><u>(</u></sup><sup>_𝐿_−</sup> 2<sup>_𝑁_</sup><sup><u>)</u></sup><sup>_<u>𝑞</u>_</sup> (1 −(1 − _𝑃𝑒_ ) _𝑤_ ( **_𝒙_** )⋅ _𝑝_ − _𝑃𝑐_ ) 





It is not hard to find that the expectation of _𝑤𝑗_ in Eq. (14) is much smaller than that in Eq. (15). In order to determine the columns corresponding to the parity-check vectors, a threshold can be used to distinguish them. 

Thirdly, it is necessary to recognize the primitive polynomial used by the encoder. In fact, there are _𝑙_ = _𝜑_ (2<sup>_𝑝_</sup> −1)∕ _𝑝_ degree- _𝑝_ primitive polynomials over _𝐺𝐹_ (2<sup>_𝑝_</sup> ) where _𝜑_ (⋅) is the Euler totient function [22]. Perform GJE on **𝐕** like Eq. (4) based on these primitive polynomials in 

838 

_M. Jiang, D. Huan, S. Liu et al._ 



**Fig. 2.** Flow chart of the proposed blind recognition method of non-binary LDPC codes. 



where a row vector **_𝒗_** _𝑖_ =<sup>(</sup> _𝑣𝑖,_ 1 _,𝑣𝑖,_ 2 _,_ … _,𝑣𝑖,𝑁_ ) is a symbol sequence converted from the _𝑖_ -th received signal sequence in **𝐑**<sup>′</sup> _𝑐_<sup>.</sup> 

# _3.2. Vector acquisition module_ 

# _3.2.1. Gauss-Jordan column elimination over 𝐺𝐹_ ( _𝑞_ ) 

GCE is used in the common binary blind identification method [7], which incorporates pivoting on the basis of Gaussian elimination. The algorithmic steps are summarized in Algorithm 1, where _𝑣𝑖,𝑗_ represents the _𝑖_ -th row and _𝑗_ -th column element of matrix **𝐕** , **_𝒗_** _𝑖,_ ∶ the _𝑖_ -th row of matrix **𝐕** , and **_𝒗_** ∶ _,𝑗_ the _𝑗_ -th column of matrix **𝐕** . 

# **Algorithm 1** GCE over _𝐺𝐹_ (2). 

turn; when the primitive polynomials are incorrect, any computed _𝑤𝑗_ will not conform to the characteristic of **_𝒙_** ∈ ℂ, as expressed in Eq. (14). Therefore, when a primitive polynomial leads to the appearance of the desired expectation in Eq. (14), the primitive polynomial is the correct one adopted by the encoder. 

Based on the above deduction, we design an iterative method for the recognition of the sparse PCMs of non-binary LDPC codes. It is divided into two iterative modules, including the Vector Acquisition Module ( _Vec-Module_ ) and the Decoding Module ( _Dec-Module_ ). The main function of the _Vec-Module_ is to obtain the parity-check vectors from the non-binary symbols by the hard decisions of demodulation outputs or the decoded results from _Dec-Module_ . The _Dec-Module_ is mainly responsible for performing the decoding on the symbol sequences by using the identified partial parity-check vectors to further improve the accuracy of recognition, so that more valid parity-check vectors can be obtained after multiple successful decodings. The flow chart of the proposed symbol-level blind recognition for the non-binary LDPC codes is shown in Fig. 2. Each step of the proposed method is described in detail below. 

# _3.1. Demodulation & conversion to non-binary symbols_ 

The coded non-binary symbol sequences are transmitted in the form of binary image bits, and the set of demodulated signal sequences with length _𝑝𝑁_ can be written as a matrix 



For GJE to be performed on codewords with fewer errors, we rank these signal sequences in order of reliability. The fewer error bits, the higher the reliability of the signal sequence. Define the error estimation variable _𝜇𝑒_ of a coded symbol sequence as the proportion of the _𝑑𝑁_ demodulated signals whose amplitudes are lower than a certain threshold _𝜂_ , then 



where _𝑐𝑎𝑟𝑑_ {⋅} represents the number of elements in a set. The total _𝐿_ received signal sequences are rearranged according to the values of _𝜇𝑒_ ( **_𝒓_** _𝑖_ ) _,𝑖_ = 1 _,_ … _,𝐿_ from small to large, and the set of rearranged sequences is denoted as a matrix **𝐑**<sup>′</sup> _𝑐_<sup>.</sup> 

In the next step, each tuple with _𝑝_ bits in the hard-decisions of the sequences in **𝐑**<sup>′</sup> _𝑐_<sup>isconvertedintoasymbolover</sup><sup>_𝐺𝐹_(</sup><sup>_𝑞_),andthesymbol-</sup> level matrix is given by 

|**Inp**|**ut: 𝐕**_𝐿_×_𝑁_|
|---|---|
|**Ou**|**tput:** Column echelon matrix **𝐔**_𝐿_×_𝑁_|
|1:|_𝑖_= 1|
|2:|**while** _𝑖_≤min{_𝐿,𝑁_} **do**|
|3:|**if** _𝑣𝑖,𝑖_= 0 **then**<br><br>|
|4:|_𝑗_= min<br>{<br>_𝑘_∣_𝑣𝑘,𝑖_= 1_,𝑘> 𝑖_<br>}|
|5:|**if** _𝑗_exists **then**|
|6:|swap(**_𝒗_**_𝑖,_∶_,_**_𝒗_**_𝑗,_∶)|
|7:|**else**<br>|
|8:|_𝑚_= min<sup>{</sup>_𝑘_∣_𝑣𝑖,𝑘_= 1_,𝑘> 𝑖_<sup>}</sup>|
|9:|**if** _𝑚_exists **then**|
|10:|swap(**_𝒗_**∶_,𝑖,_**_𝒗_**∶_,𝑚_)|
|11:|**else**|
|12:|_𝑖_=_𝑖_+ 1|
|13:|**continue**|
|14:|**end** **if**|
|15:|**end** **if**|
|16:|**end** **if**|
|17:|_𝑛_=_𝑖_+ 1|
|18:|**while** _𝑛_≤_𝑁_**do**|
|19:|**if** _𝑣𝑛,𝑖_= 1 **then**|
|20:|**_𝒗_**∶_,𝑛_=**_𝒗_**∶_,𝑛_+**_𝒗_**∶_,𝑖_|
|21:|**end** **if**|
|22:|_𝑛_=_𝑛_+ 1|
|23:|**end** **while**|
|24:|_𝑖_=_𝑖_+ 1|
|25:|**end** **while**|
|26:|Output **𝐔**=**𝐕**|



Note that in Algorithm 1, the final result is a column echelon matrix. If it is further transformed into a reduced column echelon matrix, the linear transformation carried out by this process can mine more possibilities of vector combinations. Therefore, a combination of GCE and GJE is considered, with the latter generating a reduced echelon matrix, and simultaneously we extend the Galois field to obtain Algorithm 2: GJCE over _𝐺𝐹_ ( _𝑞_ ). 

In Algorithm 2, linear row transformations on **𝐕** can be found, and they are equivalent to multiplying at the left side of **𝐕** by a new transformation square matrix **𝐓**<sup>′</sup> , in which case Eq. (5) becomes 



However, these row transformations do not affect the acquisition of the parity-check vectors in Eq. (7), because they are only applied to **𝐕** , and **𝐈** _𝑂_ undergoes only column transformations. Considering that Algorithm 2 has row swapping operations and Section 3.1 orders the received signals such that the first _𝑁_ columns of **𝐕** are the most reliable, we conceive the Algorithm 3 without row swapping to avoid the ordered codewords being shuffled again. To verify the effectiveness of canceling the row swap operation, we compare the performance of Algorithm 2 and Algorithm 3 in Section 4. 

839 

_M. Jiang, D. Huan, S. Liu et al._ 

_Digital Communications and Networks 12 (2026) 836–844_ 

**Algorithm 2** GJCE over _𝐺𝐹_ ( _𝑞_ ). 

**Input: 𝐕** _𝐿_ × _𝑁_ **Output:** Reduced column echelon matrix **𝐔** _𝐿_ × _𝑁_ 1: _𝑖_ = 1 2: **while** _𝑖_ ≤ min{ _𝐿,𝑁_ } **do** 3: **if** _𝑣𝑖,𝑖_ = 0 **then** 4: _𝑗_ = min { _𝑘_ ∣ _𝑣𝑘,𝑖_ ≠ 0 _,𝑘> 𝑖_ } 5: **if** _𝑗_ exists **then** 6: swap( **_𝒗_** _𝑖,_ ∶ _,_ **_𝒗_** _𝑗,_ ∶) 7: **else** 8: _𝑚_ = min<sup>{</sup> _𝑘_ ∣ _𝑣𝑖,𝑘_ ≠ 0 _,𝑘> 𝑖_<sup>}</sup> 9: **if** _𝑚_ exists **then** 10: swap( **_𝒗_** ∶ _,𝑖,_ **_𝒗_** ∶ _,𝑚_ ) 11: **else** 12: _𝑖_ = _𝑖_ + 1 13: **continue** 14: **end if** 15: **end if** 16: **end if** 17: **_𝒗_** ∶ _,𝑖_ = **_𝒗_** ∶ _,𝑖_ ∕ _𝑣𝑖,𝑖_ 18: **for** 1 ≤ _𝑛_ ≤ _𝑁_ and _𝑛_ ≠ _𝑖_ **do** 19: **_𝒗_** ∶ _,𝑛_ = **_𝒗_** ∶ _,𝑛_ − _𝑣𝑖,𝑛_ ⋅ **_𝒗_** ∶ _,𝑖_ 20: **end for** 21: _𝑖_ = _𝑖_ + 1 22: **end while** 

23: Output **𝐔** = **𝐕** 

**Algorithm 3** GJCE over _𝐺𝐹_ ( _𝑞_ ) without row swapping. 

**Input: 𝐕** _𝐿_ × _𝑁_ **Output:** Reduced column echelon matrix **𝐔** _𝐿_ × _𝑁_ 1: _𝑖_ = _𝑗_ = 1 2: **while** _𝑖_ ≤ _𝐿_ and _𝑗_ ≤ _𝑁_ **do** 3: **if** _𝑣𝑖,𝑗_ = 0 **then** 4: _𝑚_ = min<sup>{</sup> _𝑘_ ∣ _𝑣𝑖,𝑘_ ≠ 0 _,𝑘> 𝑗_<sup>}</sup> 5: **if** _𝑚_ exists **then** 6: swap( **_𝒗_** ∶ _,𝑗 ,_ **_𝒗_** ∶ _,𝑚_ ) 7: **else** 8: _𝑖_ = _𝑖_ + 1 9: **continue** 10: **end if** 11: **end if** 12: **_𝒗_** ∶ _,𝑗_ = **_𝒗_** ∶ _,𝑗_ ∕ _𝑣𝑖,𝑗_ 13: **for** 1 ≤ _𝑛_ ≤ _𝑁_ and _𝑛_ ≠ _𝑗_ **do** 14: **_𝒗_** ∶ _,𝑛_ = **_𝒗_** ∶ _,𝑛_ − _𝑣𝑖,𝑛_ ⋅ **_𝒗_** ∶ _,𝑗_ 15: **end for** 16: _𝑖_ = _𝑖_ + 1 17: _𝑗_ = _𝑗_ + 1 18: **end while** 19: Output **𝐔** = **𝐕** 

Let **𝐈** _𝑂_ =<sup>[</sup> **_𝒆_** 1 _,_ **_𝒆_** 2 _,_ … _,_ **_𝒆_** _𝑁_ ] denote the _𝑁_ -order identity matrix recording the parity-check vectors, where **_𝒆_** _𝑖_ is an indicator column vector of length _𝑁_ whose value is 1 only at the _𝑖_ -th row. GJCE turns **𝐕** into a reduced column echelon form matrix **𝐔** while changing **𝐈** _𝑂_ into **𝐓** = [ **_𝒆_**<sup>′</sup> 1<sup>_,_</sup><sup>**_𝒆_**′</sup> 2<sup>_,_…</sup><sup>_,_</sup><sup>**_𝒆_**</sup> _𝑁_<sup>′</sup> ]. 

# _3.2.2. Get the parity-check vectors_ 

Analysis of Eq. (14) and Eq. (15) reveals that whether **_𝒙_** belongs to ℂ<sup>⟂</sup> has a significant impact on the expected value of _𝑤𝑗_ . Dividing Eq. (14) by Eq. (15) yields: 



where the result is a small number, very close to zero. Therefore, to first determine the columns corresponding to the parity-check vectors, a threshold _𝛽_ is used, and let  denote the index set of all columns satisfying 



One possible way to select the value of _𝛽_ is to keep other simulation parameters (such as the number of inner/outer iterations) constant (without necessarily choosing a high iteration count), test the recognition accuracy under multiple different _𝛽_ values, and select the value with the highest recognition ratio. Assuming that there are _𝑠_ elements in the column set  =<sup>{</sup> _𝑖_ 1 _,𝑖_ 2 _,_ … _,𝑖𝑠_ }, the reconstructed PCM can be expressed by vectors of **𝐓** as 



# _3.2.3. Codeword cleansing_ 

Because only one round of GJCE is taken, the number of identified parity-check vectors is not sufficient. In order to further explore the parity-check relationship from the demodulated signal sequences, the codeword cleansing and reorganization should be considered. 

We set _𝑞𝑖_ to judge whether there is an error in the _𝑖_ -th row of **𝐔** , which is calculated as 



The indices of coded sequences to be deleted are given by 



After we delete these erroneous sequences, it is necessary to reorganize the matrix of coded sequences for the next round of GJCE. Since the GJCE is sensitive to the first _𝑁_ coded symbol sequences, the specific step _𝑇_ for reorganization is to change **𝐕** = [ **_𝒗_**<sup>_𝑇_</sup> 1<sup>_,_…</sup><sup>_,_</sup><sup>**_𝒗_**</sup> _𝑁_<sup>_𝑇,_</sup><sup>**_𝒗_**</sup><sup>_𝑇_</sup> _𝑁_ +1<sup>_,_…</sup><sup>_,_</sup><sup>**_𝒗_**</sup> _𝐿_<sup>_𝑇_′</sup> ] to **𝐕** = _𝑇_ [ **_𝒗_**<sup>_𝑇_</sup> _𝑁_ +1<sup>_,_…</sup><sup>_,_</sup><sup>**_𝒗_**</sup> _𝐿_<sup>_𝑇_′</sup><sup>_,_</sup><sup>**_𝒗_**</sup> 1<sup>_𝑇,_…</sup><sup>_,_</sup><sup>**_𝒗_**</sup> _𝑁_<sup>_𝑇_</sup> ] , where _𝐿_<sup>′</sup> = _𝐿_ − _𝑐𝑎𝑟𝑑_ {} is the number of symbol sequences after the error ones are deleted and **_𝒗_** _𝑖,𝑖_ = 1 _,_ … _,𝐿_<sup>′</sup> represents the _𝑖_ -th row vector of **𝐕** . 

# _3.3. Decoding module_ 

# _3.3.1. Sparsification of non-binary PCM_ 

The PCM **𝐇** obtained in the _Vec-Module_ is not generally sparse. In order to achieve good performance in the subsequent steps (such as decoding), it is necessary to sparsify **𝐇** . The detailed operations of matrix sparsification are to delete the edges in the Tanner graph that can be removed between variable nodes and check nodes with the linear combinations of the identified parity-check vectors. The sparsification algorithm used in our scheme is an extension of the binary one in [23] to _𝐺𝐹_ ( _𝑞_ ). We adopt the linear row transform over _𝐺𝐹_ ( _𝑞_ ) to iteratively lower each row weight of the PCM. The detailed steps are shown in Algorithm 4. 

The main idea of the iterative Algorithm 4 is to select a certain row of **𝐇** , then traverse all other rows one by one, and respectively add these rows to the selected row. Then the result with the smallest Hamming weight is chosen, and the selected row is replaced with it. This process is repeated until the maximum number of iterations is reached, and a sparse **𝐇** _𝑠_ is obtained. 

# _3.3.2. LDPC decoding_ 

We use **𝐇** _𝑠_ to perform the soft-decision decoding of non-binary LDPC codes (e.g. Fast Fourier Transform Belief Propagation (FFT-BP) [24,25]) on each row vector of **𝐕** with the maximum number of iterations _𝑛𝑖𝑡_ , and a new matrix **𝐕**<sup>′</sup> is obtained by replacing **𝐕** with new decoding outputs. In the next outer iteration, the input of the _Vec-Module_ is set to the matrix **𝐕** = **𝐕**<sup>′</sup> . The error rate of the symbol sequences in the updated matrix **𝐕** is greatly reduced after decoding, thereby significantly improving the recognition ratio of the parity-check vectors. 

840 

_M. Jiang, D. Huan, S. Liu et al._ 

_Digital Communications and Networks 12 (2026) 836–844_ 

**Algorithm 4** Sparsification of a random non-binary PCM. 

> **Input: 𝐇**<sup>_𝑇_</sup> = <u>[</u> **_𝒉_** 1 **_𝒉_** 2 … **_𝒉_** _𝑅_ <u>]</u> over _𝐺𝐹_ ( _𝑞_ ) with _𝑅_ rows and _𝑁_ columns, the vector of row weight **_𝒘_** = ( _𝑤_ 1 _,𝑤_ 2 _,_ … _,𝑤𝑅_ ) **Output:** Sparse PCM **𝐇** _𝑠_ 1: _𝑖𝑡𝑒𝑟_ = 1 2: **while** _𝑖𝑡𝑒𝑟_ ≤ _𝑛𝑠𝑝_ **do** 3: _𝑖_ = 1 4: **while** _𝑖_ ≤ _𝑅_ **do** 5: Select the _𝑖_ -th row of **𝐇** as **_𝒉_** _𝑖_ 6: Denote another row in **𝐇** as **_𝒉_** _𝑗 ,𝑗_ ≠ _𝑖_ 7: **for** 1 ≤ _𝑗_ ≤ _𝑅_ and _𝑗_ ≠ _𝑖_ **do** 8: **for** _𝑚_ ∈ _𝐺𝐹_ ( _𝑞_ ) and _𝑚_ ≠ 0 **do** 9: **𝐒** _𝑥_ =<sup>{(</sup> **_𝒉_** _𝑥,𝑤𝑥_ ) ∣ **_𝒉_** _𝑥_ = **_𝒉_** _𝑖_ + _𝑚_ **_𝒉_** _𝑗_ } 10: **end for** 11: **end for** 12: **_𝒉_** _𝑖_ = argmin **_𝒉_** _𝑥_ ∈ **𝐒** _𝑥 𝑤𝑥_ 13: _𝑖_ = _𝑖_ + 1 14: **end while** 15: _𝑖𝑡𝑒𝑟_ = _𝑖𝑡𝑒𝑟_ + 1 16: **end while** 

## **Table 1** 

Computational Complexity of the Proposed Method. 

|Steps|Complexity|
|---|---|
|GJCE over _𝐺𝐹_(_𝑞_)|_𝑂_(_𝑛𝐼_(_𝑛𝑂_+_𝑙_−1)_𝐿𝑁_<sup>2</sup>)|
|Get the parity-check vectors|_𝑂_(_𝑛𝐼_(_𝑛𝑂_+_𝑙_−1)(_𝐿_−_𝑁_)_𝑁_)|
|Codeword cleansing|_𝑂_(_𝑛𝐼_(_𝑛𝑂_+_𝑙_−1)(_𝐿_−_𝑁_)_𝑠_)|
|Sparse **𝐇**|_𝑂_(_𝑛𝑂𝑛𝑠𝑝𝑁𝑅_<sup>2</sup>_𝑞_)|
|FFT-BP|_𝑂_(_𝑛𝑂𝑛𝑖𝑡𝐿𝑅𝑑𝑐𝑝𝑞_)|



# _3.4. Inner iteration, outer iteration and recognition of primitive polynomial_ 

For the _Vec-Module_ , the iteration process before the maximum number of iterations _𝑛𝐼_ is reached is called the inner iteration. To test which primitive polynomial is correct, the first round of inner iteration executes _Vec-Module_ for all _𝑙_ = _𝜑_ (2<sup>_𝑝_</sup> −1)∕ _𝑝_ primitive polynomials in _𝐺𝐹_ ( _𝑞_ ), resulting in _𝑙_ different column sets  . The primitive polynomial corresponding to  with the most elements is selected as the recognition result. If the raw BER is too high and no parity-check vectors are recognized after _𝑛𝐼_ iterations, the process is terminated and the recognition fails. Otherwise, the recognition process continues. 

The process of completing an inner iteration and the _Dec-Module_ is denoted as the outer iteration, where the maximum number of iterations is _𝑛𝑂_ . The parity-check vectors obtained from each outer iteration are merged with those vectors collected in the previous iterations. In the merging process, all vectors are made linearly independent by deleting the duplicate vectors and applying GJCE to the remaining vectors. After _𝑛𝑂_ iterations, all identified parity-check vectors are combined as the final result, and the blind recognition is completed. 

# _3.5. Complexity analysis_ 

Table 1 shows the computational complexity of the proposed symbollevel blind recognition method for the non-binary LDPC codes, where _𝑑𝑐_ represents the check node degree of the sparse PCM **𝐇** _𝑠_ . 



The complexity of getting the parity-check vectors can be expressed as 

## **Table 2** 

Code Parameters. 

|(_𝑁,𝐾_)_𝐺𝐹_(2<sup>_𝑝_</sup>)LDPC|1|2|3|4|5|6|7|
|---|---|---|---|---|---|---|---|
|_𝐾_|36|80|80|50|48|72|288|
|_𝑁_|72|160|100|100|96|144|576|
|_𝐺𝐹_(2<sup>_𝑝_</sup>)|256|64|64|64|64|16|2|



## **Table 3** 

Default Values of Simulation Parameters. 

|_𝐿_<br>_𝜂_<br>_𝛽_|_𝑛𝐼_|_𝑛𝑂_|_𝑛𝑠𝑝_<br>_𝑛𝑖𝑡_|
|---|---|---|---|
|10<sup>4</sup><br>0_._5<br>0_._65|50|3|5<br>30|





The complexity of codeword cleansing can be expressed as 



The complexity of sparsing **𝐇** can be expressed as 



The complexity of FFT-BP can be expressed as 





It can be seen that when the code length doubles, the complexity of GJCE, sparse **𝐇** , and FFT-BP are significantly affected. Among them, that of sparsing **𝐇** grows cubically, while that of GJCE grows quadratically. 

# **4. Simulation results** 

Several different non-binary LDPC codes are selected for simulations, and their parameters are shown in Table 2. Note that the equivalent binary PCMs of the codes 1, 5, 6 and 7 have the same size 288 × 576. For each fixed _𝐸𝑏_ ∕ _𝑁_ 0, the proposed blind recognition method is run 50 times to get the average recognition ratio with different input raw BERs. Default values of the running parameters, which include the number of codewords _𝐿_ , the threshold _𝜂_ of the error estimation variable, the threshold _𝛽_ of parity-check vectors, the maximum numbers of inner iterations and outer iterations _𝑛𝐼_ and _𝑛𝑂_ , are presented in Table 3, respectively. 

To confirm that GJCE is better than GCE, we compare the performance based on Algorithm 3 and code 6 with default parameters in Table 3. When GCE is used, the 13th row of the Algorithm 3 is replaced with “ **for** _𝑗< 𝑛_ ≤ _𝑁_ **do** ”. Fig. 3 shows the average recognition ratio of the two algorithms with different input raw BERs. It can be seen that GJCE outperforms GCE in terms of recognition performance. The av- 

841 

_M. Jiang, D. Huan, S. Liu et al._ 

_Digital Communications and Networks 12 (2026) 836–844_ 



**Fig. 3.** The relationship between the average recognition proportion and the input BER for GJCE and GCE. 

**Fig. 5.** The relationship between the average recognition proportion of paritycheck vectors and the input BER obtained by blind recognition of LDPC code 5 at bit level and symbol level, respectively. 

**Fig. 4.** The relationship between the average recognition proportion and the input BER for Algorithm 2 and Algorithm 3. 

**Fig. 6.** LDPC code 5 recognition results with different inner and outer iterations. 

erage recognition ratio of GJCE is about 41% higher than that of GCE when the input raw BER is 3 _._ 39 × 10<sup>−3</sup> . 

To further confirm that Algorithm 3 performs better than Algorithm 2 as described in Section 3, we compare the performance of the two algorithms for code 4 with default parameters in Table 3. Fig. 4 shows the significant advantage of Algorithm 3 over Algorithm 2. When the input BER is in the interval of (4 _._ 2 _,_ 5 _._ 1) × 10<sup>−3</sup> , the average recognition ratio of Algorithm 3 is more than 7% higher than that of Algorithm 2. Therefore, we adopt Algorithm 3 in the following simulations. 

As for the reasons why we adopt symbol-level blind recognition instead of the bit-level scheme, Fig. 5 shows the difference in recognition performance between symbol-level and bit-level blind recognitions for code 5 with only one outer iteration. In this case, the bit-level scheme can completely identify the PCM of this non-binary LDPC code at an input raw BER of about 2 _._ 2 × 10<sup>−3</sup> , while that of the symbol-level scheme is about 3 _._ 7 × 10<sup>−3</sup> , which is 68 _._ 18% higher than the former. 

Changing the maximum number of inner iterations for the blind recognition of code 5 and keeping the other parameters consistent with Table 3, the upper part of Fig. 6 shows the average recognition ratios of parity-check vectors with different numbers of inner iterations. It is not difficult to see that the increase of the number of inner iterations _𝑛𝐼_ can noticeably enhance the recognition ratio at the raw BER inter- 

val of (3 _._ 8 _,_ 5 _._ 7) × 10<sup>−3</sup> . However, the overall performance improvement is getting smaller. Therefore, _𝑛𝐼_ is preferred to be set to 50 in our blind recognition simulations. 

Similarly, keeping the other parameters fixed and changing the maximum number of outer iterations for code 5, the lower part of Fig. 6 illustrates the improvement of the blind recognition ratio with different numbers of outer iterations. When the maximum number of outer iterations is set to 3, our proposed symbol-level blind recognition can achieve near-optimal performance. In this case, when the input BER is at 4 _._ 7 × 10<sup>−3</sup> , the average recognition ratio can be improved from 0.2 with one outer iteration to about 0.9 with _𝑛𝑂_ = 3. However, more than three outer iterations hardly improve the blind recognition performance. Hence, it can be concluded that the number of outer iterations _𝑛𝑂_ is reasonably set to 3. 

To explore the blind recognition performance of non-binary LDPC codes over different Galois field with the same size binary images of PCMs, the four codes 1, 5, 6, and 7 are tested according to the conditions in Table 3, and the results are given in Fig. 7. The figure indicates that when the binary images of PCMs have the same size, the proposed method tends to have better recognition performance for codes 

842 

_M. Jiang, D. Huan, S. Liu et al._ 



**Fig. 7.** The relationship between the average recognition proportion and the input BER in different Galois fields. 



**Fig. 8.** The relationship between average recognition proportion and the input BER for different code lengths and code rates. 

over higher-order Galois fields, and the maximum raw BER at which PCM can be recognized completely is around 4 _._ 2 × 10<sup>−3</sup> . 

The performance polylines of 2 and 4 in Fig. 8 show the difference in blind recognition performance of LDPC codes with different code lengths. Note that 2 and 4 have the same code rate. The PCM of 4 can be completely reconstructed when the input BER is 3 _._ 7 × 10<sup>−3</sup> , but the same performance achieved for 2 requires the BER less than or equal to 2 _._ 5 × 10<sup>−3</sup> . When the input BER is 3 _._ 7 × 10<sup>−3</sup> , increasing the code length from 100 to 160 (a 60% improvement) results in the recognition rate dropping from 1 to 0. This illustrates that the proposed method performs better at the blind recognition of shorter non-binary LDPC codes, which is consistent with the methods proposed for binary LDPC codes in other literature. 

The effect of the code rate on the blind recognition ratios of our proposed method is also given in Fig. 8. The LDPC codes used in the simulation are 3 with code rate 4∕5 and 4 with code rate 1∕2. Observing the left endpoints of the two polylines, it can be seen that for 3 and 4, the proposed method can completely identify PCMs when the input raw BERs are 1 _._ 5×10<sup>−3</sup> and 3 _._ 7×10<sup>−3</sup> , respectively. When the input BER is 3 _._ 7 × 10<sup>−3</sup> , increasing the code rate from 1∕2 to 4∕5 (a 60% improvement) results in the recognition rate dropping from 1 to 0. This 

_Digital Communications and Networks 12 (2026) 836–844_ performance comparison verifies that the proposed method has a better recognition ratio for the non-binary LDPC codes with lower code rates. 

# **5. Conclusion** 

This paper proposes a blind recognition method for the non-binary LDPC codes, which involves inner and outer iterative processes of searching for parity-check relations. The search for parity-check relations in an inner iteration is achieved using GJCE, while the decoding of non-binary LDPC codes is used in an outer iteration to reduce the BER of the next outer iteration, where a non-binary matrix sparsification algorithm is employed to improve performance. 

Simulation results show that the proposed method is quite suitable for the non-binary LDPC codes when the numbers of inner and outer iterations are sufficiently large. Besides, the symbol-level blind recognition scheme is more suitable for the non-binary LDPC codes than the bit-level one, because the former can achieve about 68.18% higher tolerance to the input raw BER than the latter. The limitations and future work of this paper can be summarized as follows: 

- It is found that the proposed method performs better for blind recognition of LDPC codes with shorter code lengths or lower code rates. We will therefore consider ways to further improve the blind recognition performance of non-binary LDPC codes with longer code lengths or higher code rates in the future. 

- The applicability of the proposed method to irregular non-binary LDPC codes remains unknown and could be explored in the future. 

- The complexity of some steps in this paper grows cubically or quadratically with the code length. Simplifying the complexity of blind recognition is also one of the future research directions. 

# **CRediT authorship contribution statement** 

**Ming Jiang:** Writing – review & editing, Writing – original draft, Validation, Supervision, Methodology, Funding acquisition, Conceptualization. **Dongrui Huan:** Visualization, Validation, Software, Investigation, Formal analysis, Data curation, Conceptualization. **Shiqiu Liu:** Writing – review & editing, Writing – original draft, Validation, Funding acquisition. **Junhui Zhao:** Writing – review & editing, Writing – original draft, Validation. 

# **Declaration of competing interest** 

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper. 

# **Acknowledgements** 

This work is supported in part by the National Natural Science Foundation of China under Research Grant 62331002. 

# **References** 

- [1] R. Gallager, Low-density parity-check codes, IRE Trans. Inf. Theory 8 (1) (1962) 21–28. 

- [2] H.-C. Wu, Y. Wu, J.C. Principe, X. Wang, Robust switching blind equalizer for wireless cognitive receivers, IEEE Trans. Wirel. Commun. 7 (5) (2008) 1461–1465. 

- [3] J.D. Ellis, M.B. Pursley, Integration of adaptive modulation and channel coding with fountain coding for packet radio systems, IEEE Trans. Commun. 63 (5) (2015) 1510–1521. 

- [4] D. Jo, S. Kwon, D.-J. Shin, Blind reconstruction of BCH codes based on consecutive roots of generator polynomials, IEEE Commun. Lett. 22 (5) (2018) 894–897. 

- [5] J. Wang, C. Tang, H. Huang, H. Wang, J. Li, Blind identification of convolutional codes based on deep learning, Digit. Signal Process. 115 (2021) 103086. 

- [6] T. Xia, H.-C. Wu, Novel blind identification of LDPC codes using average LLR of syndrome a posteriori probability, IEEE Trans. Signal Process. 62 (3) (2013) 632–640. 

- [7] G. Sicot, S. Houcke, J. Barbier, Blind detection of interleaver parameters, Signal Process. 89 (4) (2009) 450–462. 

843 

_M. Jiang, D. Huan, S. Liu et al._ 

_Digital Communications and Networks 12 (2026) 836–844_ 

- [8] X. Bao, Y. Huang, G. Wang, Reconstruct LDPC codes in a noisy environment, in: 2015 IEEE International Conference on Progress in Informatics and Computing (PIC), 2015, pp. 458–462. 

- [9] M. Cluzeau, Block code reconstruction using iterative decoding techniques, in: 2006 IEEE International Symposium on Information Theory, 2006, pp. 2269–2273. 

- [10] W. Wang, H. Peng, L. Ji, Blind identification of LDPC codes based on decoding, in: 2017 International Conference on Computer Technology, Electronics and Communication (ICCTEC), 2017, pp. 998–1001. 

- [11] Q. Liu, H. Zhang, G. Shen, F. Mei, A fast reconstruction of the parity-check matrices of LDPC codes in a noisy environment, Comput. Commun. 176 (2021) 163–172. 

- [12] Y. Ding, Z. Huang, J. Zhou, Blind recognition of sparse parity-check matrices of lowdensity parity-check codes in the presence of noise, IET Commun. 17 (4) (2023) 418–427. 

- [13] Y. Peidong, P. Hua, G. Kexian, et al., LDPC code reconstruction based on algorithm of finding low weight code-words, J. Commun. 38 (6) (2017) 108–117. 

- [14] Q. Liu, H. Zhang, P. Yu, G. Wang, Z. Qiu, A two-step screening algorithm to solve linear error equations for blind identification of block codes based on binary Galois field, KSII Trans. Int. Inf. Syst. 15 (9) (2021) 3458–3481. 

- [15] M. Guan, Q. Chen, M. Zhu, B. Bai, Blind recognition of non-binary ldpc codes based on ant colony optimization, China Commun. 21 (10) (2024) 59–69. 

- [16] M.C. Davey, D.J. MacKay, Low density parity check codes over GF(q), in: 1998 Information Theory Workshop (Cat. No. 98EX131), IEEE, 1998, pp. 70–71. 

- [17] G. Burel, R. Gautier, Blind estimation of encoder and interleaver characteristics in a non cooperative context, in: IASTED International Conference on Communications, Internet and Information Technology, ACTA Press, Scottsdale, AZ, USA, 2003, pp. 275–280. 

- [18] M. Cluzeau, M. Finiasz, Recovering a code’s length and synchronization from a noisy intercepted bitstream, in: 2009 IEEE International Symposium on Information Theory, IEEE, 2009, pp. 2737–2741. 

- [19] S. Ramabadran, A. Madhu Kumar, W. Guohua, T. Shang Kee, Blind recognition of LDPC code parameters over erroneous channel conditions, IET Signal Process. 13 (1) (2019) 86–95. 

- [20] W. Ryan, S. Lin, Channel Codes: Classical and Modern, Cambridge University Press, 2009. 

- [21] R. Backhouse, B. Carre, A comparison of Gaussian and Gauss-Jordan elimination in regular algebra, Int. J. Comput. Math. 10 (3–4) (1982) 311–325. 

- [22] E. Serpedin, T. Chen, D. Rajan, Mathematical Foundations for Signal Processing, Communications, and Networking, CRC Press, 2017. 

- [23] B. Xin, Z. Lei-ke, H. Ke, Y. Ling, A method of restructuring LDPC parity-check matrix, J. Univ. Electron. Sci. Tech. China 45 (2) (2016) 192–196. 

- [24] L. Barnault, D. Declercq, Fast decoding algorithm for LDPC over GF(2/sup q/), in: Proceedings 2003 IEEE Information Theory Workshop, 2003, pp. 70–73 (Cat. No. 03EX674). 

- [25] D. Declercq, M. Fossorier, Decoding algorithms for nonbinary LDPC codes over GF ( _𝑞_ ), IEEE Trans. Commun. 55 (4) (2007) 633–643. 

**Ming Jiang** received the B.Sc., M.S., and Ph.D. degrees in communication and information engineering from Southeast University, Nanjing, China, in 1998, 2003, and 2007, respectively. He is currently an Associate Professor with the National Mobile Communications Research Laboratory, Southeast University. His research interests include coding and modulation technology. 

**Dongrui Huan** received the M.S. degree from Southeast University, Nanjing, China, in 2024. From 2021 to 2024, he was a master’s degree candidate with the National Mobile Communications Research Laboratory, Southeast University. His research interests include channel coding and artificial intelligence-assisted communication. 

**Shiqiu Liu** received the Ph.D. degree from Nanyang Technological University, Singapore, in 2016. From 2016 to 2018, she was a Post-Doctoral Fellow with the Institute of Network Coding, The Chinese University of Hong Kong. From 2018 to 2021, she was an Associate Research Fellow with the School of Electronics and Communication Engineering, Sun Yat-Sen University. She is now an Assistant Researcher with the Peng Cheng Laboratory. Her research interests include coding for distributed storage systems and algebraic coding theory. 

**Junhui Zhao** received the M.S. and Ph.D. degrees from Southeast University, Nanjing, China, in 1998 and 2004, respectively. From 1998 to 1999, he worked with the Nanjing Institute of Engineers at ZTE Corporation. Then, he worked as an Assistant Professor in 2004 at the Faculty of Information Technology, Macao University of Science and Technology, and continued there till 2007 as an Associate Professor. In 2008, he joined Beijing Jiaotong University as an Associate Professor, where he is currently a Professor at the School of Electronics and Information Engineering. His current research interests include wireless and mobile communications and the related applications, which contain 5G/6G mobile communication technology, high-speed railway communications, vehicle communication networks, and wireless localization. 

844 

