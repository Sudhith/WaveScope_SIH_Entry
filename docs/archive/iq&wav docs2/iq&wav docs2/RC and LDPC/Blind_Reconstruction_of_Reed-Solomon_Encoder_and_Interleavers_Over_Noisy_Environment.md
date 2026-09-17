IEEE TRANSACTIONS ON BROADCASTING, VOL. 64, NO. 4, DECEMBER 2018 

830 

# Blind Reconstruction of Reed-Solomon Encoder and Interleavers Over Noisy Environment 

Swaminathan R , A. S. Madhukumar, _Senior Member, IEEE_ , Guohua Wang, and Ting Shang Kee 

**_Abstract_ —Blind estimation of code and interleaver parameters is useful in smart storage systems and ubiquitous communication applications such as adaptive modulation and coding, reconfigurable radio systems, non-cooperative radio systems, etc. In this paper, we analyze Reed-Solomon (RS) encoded data stream and propose blind estimation algorithms to identify RS code parameters. We also provide algorithms to estimate block interleaver parameters from RS coded and block interleaved data stream. In addition, synchronization compensation through appropriate bit/symbol positioning is integrated with the proposed code and interleaver parameter estimation algorithms. Simulation results validating the proposed algorithms are given for various test cases involving both erroneous and non-erroneous scenarios. Moreover, the accuracy of estimation of RS code and block interleaver parameters are also given with detailed inferences for different modulation schemes, codeword length, and code dimension values. It has been inferred that the accuracy of parameter estimation improves with decrease in code dimension and codeword length values of RS codes. Further, the accuracy of estimation of lower modulation order schemes is better when compared to higher modulation order schemes as expected. It has also been noted that the proposed code and interleaver parameter estimation algorithms for noisy environment consistently outperform the algorithms proposed in the prior works.** 

**_Index Terms_ —Adaptive modulation and coding, blind reconstruction, block interleaver, data storage systems, non-cooperative systems, and Reed-Solomon (RS) codes.** 

## I. INTRODUCTION 

ORWARD error correcting (FEC) codes and interleavers **F** are primarily used to counteract random and burst errors, respectively, in digital storage and communication systems. Blind reconstruction of code and interleaver parameters plays a vital role in non-cooperative scenarios [1] and [2], which exist particularly in military, spectrum surveillance, signals intelligence (SIGINT), and communications intelligence (COMINT) systems. Further, it will also provide additional advantages in applications such as adaptive modulation and coding, satellite communication systems, data storage systems, cognitive 

Manuscript received July 17, 2017; revised December 5, 2017; accepted January 3, 2018. Date of publication February 6, 2018; date of current version December 7, 2018. _(Corresponding author: Swaminathan R.)_ 

S. R and A. S. Madhukumar are with the School of Computer Science and Engineering, Nanyang Technological University, Singapore 639798 (e-mail: sramabadran@ntu.edu.sg; asmadhukumar@ntu.edu.sg). 

G. Wang and T. Shang Kee are with Temasek Laboratories, Nanyang Technological University, Singapore 639798 (e-mail: guowang@ntu.edu.sg; skting@ntu.edu.sg). 

Color versions of one or more of the figures in this paper are available online at http://ieeexplore.ieee.org. Digital Object Identifier 10.1109/TBC.2018.2795461 

radio or reconfigurable receiver systems, etc. It is mandatory to reconstruct/estimate the FEC code parameters at the receiver in the case of non-cooperative systems. This is because, complete information about the code parameters used in the transmitter may not be available at the receiver. In the case of adaptive modulation and coding (AMC) systems, modulation and coding parameters are usually communicated to the receiver through control channel. Blind recognition of related parameters will lead to conservation of channel resources in such cases as mentioned in [3]–[5]. It is to be noted that wireless sensor networks (WSNs) also adopt AMC and the usage of blind parameter estimation algorithms help to reduce transmission overheads and total energy consumption of WSNs [3]. In most of the broadcast/communication applications, the code and interleaver parameters are known at the receiver. With the evolution of modern digital communication systems, designing separate decoding system for every broadcast/communication application is a costly and a tedious process. Therefore, it is essential to design an intelligent broadcast/communication receiver system which adapts itself to any specific broadcast/communication applications as suggested in [6] and [7]. In addition, it is also mandatory to blindly estimate the code and interleaver parameters for the intelligent receiver system or reconfigurable cognitive-radio-based broadcast/communication receiver system in order to adapt to the variations in the channel coding schemes for extracting the original data symbols [1]. Apart from the above applications, the parameter estimation techniques is also useful in the study of DNA sequences to identify possible error correcting codes in the genetic code [8] and [9]. 

Various methods for the blind estimation of coding and interleaver parameters are available in the recent literature. In [6]–[10], the blind recognition of convolutional code parameters was reported. In addition, interesting dual code properties were proposed in [11] for blind parameter estimation of convolutional codes. It is to be noted that the parameter estimation of convolutional codes was restricted to binary field (i.e., Galois Field GF(2)) in [6]–[11] and was extended to _GF(_ 2<sup>_m_</sup> _)_ case in [12] assuming noiseless environment. The blind recognition of binary cyclic codes was carried out in [13]. In [14], the blind recognition algorithms were proposed for estimating punctured convolutional code parameters. In [15], an algebraic method for identification of puncturing pattern over noisy transmission was proposed. Recently, in [16], code classification algorithms were proposed to classify the incoming FEC coded symbols among block coded, convolutionally coded, and uncoded symbols. Further, in [17], the blind recognition of codeword length 

0018-9316 ⃝c 2018 IEEE. Personal use is permitted, but republication/redistribution requires IEEE permission. See http://www.ieee.org/publications_standards/publications/rights/index.html for more information. 

Authorized licensed use limited to: GITAM University. Downloaded on September 13,2026 at 07:05:03 UTC from IEEE Xplore.  Restrictions apply. 

R _et al._ : BLIND RECONSTRUCTION OF RS ENCODER AND INTERLEAVERS OVER NOISY ENVIRONMENT 

831 

for various non-binary error correcting codes was extensively studied for noisy environment. In [18], the blind estimation of Reed-Solomon (RS) encoder was reported for noisy scenario. The algorithm in [18] was based on Barbier’s dual code method [19]. The blind encoder identification technique based on the average log-likelihood ratio (LLR) of syndrome a posteriori probability (SPP) was proposed for low-density parity-check (LDPC), RS, and convolutional codes in [3], [4], and [5], respectively. 

Interleaver, which follows FEC encoder, plays a vital role in communication and storage systems to distribute the burst errors. In general, the systematic interleavers can be classified into block and convolutional interleavers. Algorithms for parameter estimation of block interleaver were proposed and analyzed in [19] and [20]. Here, the received data matrix is converted into row or column echelon form using Gauss-Jordan elimination through pivoting (GJETP) process [21]. The algorithm in [19] estimates the interleaver period based on the number of ones in row echelon form. The interleaver period along with the number of rows and columns of block interleaver matrix were estimated in [20] for convolutional encoded data based on the number of zeros in column echelon form. It is to be noted that the methodologies in [19] and [20] were valid only for binary coded data. The interleaver period estimation algorithm for block interleaver was extended to non-binary (RS coded) data in [22]. In [23]–[25], the algorithms for blind estimation of convolutional interleaver parameters were reported assuming linear block encoded, convolutional coded, and RS coded data symbols, respectively. However, the algorithms in [23] and [24] for noisy environment were restricted to binary field and the algorithm was restricted to noiseless environment in [25]. Finally, the code classification and code parameter estimation techniques for various FEC codes over non-erroneous scenario were studied in [1] with greater details. 

RS codes, which is a special class of non-binary BoseChaudhuri-Hocquenghem (BCH) codes [26], are widely used in data storage, deep space, Digital video broadcasting (DVB), and satellite communication systems. Further, block interleavers play a vital role in error control systems compared to other interleavers. In this manuscript, we propose algorithms for estimating the parameters of block interleavers and associated RS codes. RS outer code followed by interleaver plays a vital role in concatenated codes, which are more prominently used in DVB-Terrestrial (DVB-T) systems [27] and compact disk (CD). Two levels of coding (i.e., inner and outer code) are usually applied to achieve desired error performance in case of serial concatenated codes. The input data is first encoded using outer code and then sent to interleaver. The interleaved data is further encoded using inner code. RS outer code followed by interleaver and convolutional inner code are widely used in applications such as space communication, DVB [27], and worldwide interoperability for microwave access (WiMAX) systems. 

The following sections discuss the limitations of the existing approaches within the context of current research and major contributions of the proposed work. 

## _A. Motivations_ 

The main motivations behind the proposed work are given as follows: 

- In a non-cooperative system, it is always mandatory to recognize the code and interleaver parameters at the receiver for decoding and de-interleaving, respectively. 

- To propose an intelligent broadcast or communication receiver system which adapts itself to any specific broadcast or communication applications by estimating the code and interleaver parameters. 

- Previously proposed algorithm in [17] for blind reconstruction of RS encoder can recognize only codeword length. However, generator polynomial and code dimension are mandatory for decoding RS coded symbols. 

- The LLR-based technique proposed for RS codes in [4] assumes a predefined candidate set of RS encoders at the transmitter and receiver. Further, the bit position adjustment parameter to achieve time synchronization is not recognized. 

- In the prior works, the block interleaver parameter estimation algorithms were restricted to convolutional encoded data. Furthermore, only interleaver period of block interleaver was estimated for non-binary RS codes and the same is not sufficient to de-interleave the coded symbols. Therefore, to the best of our knowledge, algorithms or methodologies have not been proposed for estimating all block interleaver parameters considering non-binary codes along with symbol position adjustment parameter to achieve time synchronization. 

- It is also mandatory to propose algorithms for blind estimation of interleaver and RS outer code parameters to complete the parameter estimation process of serial concatenated codes. 

- Finally, the accuracy of estimation of RS code and interleaver parameters and its inferences are not extensively reported in the literature. 

## _B. Contributions_ 

The major contributions of this manuscript are given as follows: 

- Algorithms for the blind recognition of RS code parameters such as codeword length _n_ , code dimension _k_ , number of bits per symbol _m_ , primitive polynomial _p_ and generator polynomial _g(x)_ are given for non-erroneous (noiseless) and erroneous (noisy) scenarios. 

- Algorithms are proposed for the joint recognition of RS code and block interleaver parameters for erroneous (noisy) scenario. Matrix and helical scan interleavers are the types of block interleavers taken into consideration in the present work. Moreover, interleaver period _β_ , number of rows _Nr_ and columns _Nc_ of interleaver matrix, and helical array step size _d_ are the block interleaver parameters estimated from the incoming erroneous, nonsynchronized, and non-binary coded data symbols. 

- Bit/symbol position adjustment to achieve frame synchronization is also integrated with the proposed code and interleaver parameter estimation algorithms. 

Authorized licensed use limited to: GITAM University. Downloaded on September 13,2026 at 07:05:03 UTC from IEEE Xplore.  Restrictions apply. 

IEEE TRANSACTIONS ON BROADCASTING, VOL. 64, NO. 4, DECEMBER 2018 

832 

- Accuracy of parameter estimation of RS codes and block interleavers for various test cases considering different modulation schemes, codeword length, and code dimension values is demonstrated to prove the robustness of the algorithms. _M_ −ary quadrature amplitude modulation ( _M_ −QAM) and _M_ −ary phase-shift keying ( _M_ −PSK) schemes are considered in our simulation studies. 

• Finally, performance of the proposed algorithms is also compared with the prior works reported in the literature. The proposed algorithms can be integrated with convolutional inner code parameter estimation algorithms proposed in [6]–[10] to complete the parameter estimation process of serial concatenated codes. However, in this manuscript, we have restricted our work to the estimation of RS code and block interleaver parameters alone. It is also to be noted that together with the blind channel estimation techniques given in [28] and [29], the proposed code and interleaver parameter estimation techniques with blind frame synchronization will pave the way for designing a blind/intelligent/reconfigurable receiver system. 

## _C. Organization of the Manuscript_ 

The manuscript is organized as follows. In Section II, the blind reconstruction of RS encoder over non-erroneous and erroneous scenarios is discussed with greater details. Further, in Section III, the parameter estimation algorithms for block interleavers over RS codes are given. In Section IV, simulation results and related discussions are given for various case studies. Finally, concluding remarks are given in Section V. 

## II. PARAMETER ESTIMATION OF RS CODES WITHOUT INTERLEAVER 

Here, in this section, we discuss the parameter estimation of RS codes without interleaver. Firstly, a brief introduction about RS codes is given. After that the parameter estimation process is explained with the help of a block diagram. Further, methodologies for parameter estimation over erroneous and non-erroneous scenarios are discussed. 

## _A. Reed-Solomon Codes_ 

RS codes belong to a special class of non-binary BCH codes. The code symbols generated from RS codes belong to _GF(_ 2<sup>_m_</sup> _)_ , where _m_ denotes the number of bits per symbol and _m_ ≥ 3. Let _α_ be a primitive element of _GF(_ 2<sup>_m_</sup> _)_ such that _α_<sup>2</sup><sup>_m_−1</sup> = 1. In the case of _t_ error correcting _(n, k)_ RS codes, _α, α_<sup>2</sup> _, . . . , α_<sup>2</sup><sup>_t_</sup> are the roots of the generator polynomial _g(x)_ with degree _n_ − _k_ , which is given by 



where _φi(x)_ is the minimal polynomial of _α_<sup>_i_</sup> . Since _α_<sup>_i_</sup> is an element of _GF(_ 2<sup>_m_</sup> _)_ , _φi(x)_ = _x_ − _α_<sup>_i_</sup> . Hence, _g(x)_ can be written as 



From (2), it is observed that _g(x)_ has 2t+1 non-zero terms. Since _g(x)_ is _n_ − _k_ degree polynomial, it can be written as 

_n_ − _k_ = 2 _t_ . In a nutshell, RS code with symbols from _GF(_ 2<sup>_m_</sup> _)_ has the following parameters [26]: 

- Codeword length _n_ = 2<sup>_m_</sup> − 1 

- Number of parity check symbols _n_ − _k_ = 2 _t_ 

- Code dimension _k_ = 2<sup>_m_</sup> − 1 − 2 _t_ 

• Minimum hamming distance _d_ min = 2 _t_ + 1 In this manuscript, we denote RS encoded data symbols as RS _(n, k, m, p)_ , where _n_ , _k_ , _m_ , and _p_ denote the codeword length, code dimension, number of bits per symbol, and integer representation of primitive polynomial _p(x)_ , respectively. 

## _B. Code Parameter Estimation Process_ 

The generic block diagram for the parameter estimation of RS codes is given in Fig. 1. The RS coded symbols are converted into binary data and then modulated using appropriate modulation schemes for storage or transmission. In the receiver side, after demodulation, the RS code and bit position adjustment parameters are estimated from binary coded data symbols by varying _m_ , corresponding primitive polynomials _p(x)_ , and bit position adjustment _φ_ . We also discuss the parameter estimation when the receiver frames are not properly synchronized. In order to analyze such cases, we introduce bit offset at the receiver. The receiver only knows that the incoming data is RS coded without knowing the code parameters. 

## _C. Parameter Estimation Over Non-Erroneous Scenario_ 

The parameter estimation of RS codes over non-erroneous scenario has been explained using Algorithm 1. The incoming binary symbols after demodulation are converted into nonbinary RS coded symbols while simultaneously varying _m_ , primitive polynomials _p(x)_ corresponding to _m_ , and bit posi’ tion adjustment parameter _φ_ . Note that _p_ = primpoly _(m,_ ‘ _all )_ returns all primitive polynomials _p(x)_ corresponding to _m_ in an integer form, where _m_ ≥ 3. For instance, _p_ = 37 represents the polynomial _p(x)_ = _x_<sup>5</sup> + _x_<sup>2</sup> + 1 due to the fact that 3710 = 1 0 0 1 0 12. After converting the incoming binary data symbols into non-binary symbols between 0 and 2<sup>_m_</sup> − 1, a Galois field (GF) array is created. This array comprises of GF elements between 0 and 2<sup>_m_</sup> − 1 and it interprets the integers in the array with respect to a specific primitive polynomial for that field. The GF array, which comprises of RS coded symbols, is reshaped into a matrix _S_ of size _a_ × _b_ , where _a_ and _b_ denote the number of rows and columns of _S_ , respectively. Since the matrix contains coded data symbols, it is called data matrix. The rank and rank ratio of _S_ are calculated by performing finite-field Gauss elimination process [22]. The rank ratio refers to the ratio of the rank of a matrix to the number of columns. The rank of a matrix is the number of linearly independent rows/columns of a matrix. It can be obtained by transforming the given matrix into its row/column echelon form using Gauss elimination method. The number of non-zero rows/columns of row/column echelon form gives the rank. In this paper, column-wise operation is performed and the column echelon form of _S_ is denoted by _F_ . Please note that the similar operations can be performed row-wise as well. As RS coded symbols belong to finite-field or GF, finite-field 

Authorized licensed use limited to: GITAM University. Downloaded on September 13,2026 at 07:05:03 UTC from IEEE Xplore.  Restrictions apply. 

R _et al._ : BLIND RECONSTRUCTION OF RS ENCODER AND INTERLEAVERS OVER NOISY ENVIRONMENT 

833 







Fig. 1. Generic block diagram for parameter estimation of RS codes. 

**Algorithm 1:** Estimation of RS Code Parameters (NonErroneous Scenario) 

**Notations:** Let _φ_ denotes the bit position adjustment to achieve synchronization. _b_ and _a_ indicate the number of columns and rows of data matrix _S_ , respectively. The rank and rank ratio of _S_ are denoted by _ρ(m, p, φ)_ and _ρ_<sup>′</sup> _(m, p, φ)_ , respectively and _F_ denotes the column echelon form of _S_ . Finally, _m_ est, _n_ est, _k_ est, _p_ est, and _φ_ est denote the estimate of _m_ , _n_ , _k_ , _p_ , and _φ_ , respectively **Assumptions:** _a_ ≥ 2 _b_ , _m_ ∈ [ _m_ min _, m_ max], _φ_ ∈ [0 _, ((_ 2<sup>_m_</sup> − 1 _)m)_ − 1] and the incoming bit stream is assumed to be RS encoded. 

- 1: **for** _m_ = _mmin_ : _mmax_ **do** 

   - 2: _p_ = _primpoly(m,_ ‘ _all_<sup>′</sup> _)_ ; 

   - 3: **for** _φ_ = 0 : _((_ 2<sup>_m_</sup> − 1 _)m)_ − 1 **do** 

4: Shift _φ_ bit positions and convert the binary data symbols into the respective elements of GF using _p_ ; 5: Reshape the RS encoded GF elements into a data matrix _S_ of size _a_ × _b_ , where _b_ = 2<sup>_m_</sup> − 1; 6: Use finite-field Gauss elimination process in _GF(_ 2<sup>_m_</sup> _)_ to convert _S_ into _F_ ; 7: Compute _ρ(m, p, φ)_ from the number of non-zero columns in _F_ ; 8: Compute _ρ_<sup>′</sup> _(m, p, φ)_ = _ρ(m, p, φ)/b_ ; **end** 

## **end** 

9: Obtain [ _m_ est _, p_ est _, φ_ est] = argmin _(ρ_<sup>′</sup> _(m, p, φ))_ , _m,p,φ n_ est = 2<sup>_m_est</sup> − 1, and _k_ est = _ρ(m_ est _, p_ est _, φ_ est _)_ ; 

Gauss elimination method has to be used instead of Gauss elimination to evaluate rank and rank ratio. From the rank ratio values, RS code parameters _m_ , _n_ , _k_ , and _p(x)_ along with bit position adjustment parameter _φ_ are estimated. Note that when rank of _S_ is equal to min _(a, b)_ or rank ratio is equal to unity or when all the columns and rows of _S_ are linearly independent, then _S_ is called full rank matrix. If the rank of _S_ is less than min _(a, b)_ or rank ratio is less than unity or when there is at least one column/row that is dependent on other columns/rows, then _S_ is called rank deficient matrix. 

While varying _m_ in Algorithm 1, it is to be noted that _b_ is also varied, since _b_ = 2<sup>_m_</sup> − 1. The correct combination of [ _m, p, φ_ ], which minimizes rank ratio _ρ_<sup>′</sup> _(m, p, φ)_ , has been chosen as the estimated RS code and bit position adjustment parameters as mentioned in step 9 of Algorithm 1. The reason for rank deficiency is explained as follows: Firstly, we demonstrate the rank deficiency and full rank phenomena using RS _(_ 7 _,_ 3 _,_ 3 _,_ 11 _)_ . In Fig. 2(a) and Fig. 2(b), the rank ratio and rank values of _S_ are plotted against the number of columns _b_ by assuming that the incoming data is synchronized for RS code RS _(_ 7 _,_ 3 _,_ 3 _,_ 11 _)_ considering non-erroneous and erroneous scenarios, respectively. From Fig. 2(a), it is inferred that when _b_ is a multiple of _n_ , rank deficiency is obtained. Further, for the case when _b_ is not a multiple of _n_ , full rank is obtained. From Fig. 2(b), it is observed that full rank is obtained irrespective of the number of columns for erroneous scenario (detailed explanation for Fig. 2(b) is given in Section II-D). 

In the manuscript, we have used systematic encoding to explain the rank deficiency and full rank phenomena with better clarity. However, the proposed algorithms also work in the case of non-systematic encoding. Due to inherent property of systematic RS codes, _n_ coded output data symbols depend on _k_ uncoded input data symbols or each parity symbol is a linear combination of information symbols [22]. In the case of nonsystematic RS codes, each of _n_ data symbols will be a linear combination of _k_ symbols [17]. Hence, _α_<sup>′</sup> · _n_ output symbols of _S_ depend on _α_<sup>′</sup> · _k_ symbols, where _α_<sup>′</sup> is an integer and _α_<sup>′</sup> ≥ 1. As depicted in Fig. 3, it is observed that _α_<sup>′</sup> codewords in all the rows will be aligned properly in the same column only for the case when _b_ is a multiple of _n_ , i.e., _b_ = _α_<sup>′</sup> · _n_ . Note that Fig. 3 is shown for the case when _α_<sup>′</sup> = 1. If the data (i.e., independent) and parity (i.e., dependent) symbols in all the rows are aligned properly in the same column as shown in Fig. 3, the linear relation is satisfied in all the rows. Therefore, there will exist linear relations between columns in _S_ . After converting _S_ into _F_ through finite field Gauss elimination process [22], all _α_<sup>′</sup> · _(n_ − _k)_ dependent columns in _S_ will be eliminated. There will be only _α_<sup>′</sup> · _k_ non-zero or independent columns out of _b_ columns and hence, rank deficiency will be obtained. The deficient rank value for the case when _b_ = _α_<sup>′</sup> · _n_ is given by _α_<sup>′</sup> · _k_ . The finite field Gauss elimination process converts a given matrix, whose elements belong to a finite field, into a row or column echelon form by eliminating all the dependent 

Authorized licensed use limited to: GITAM University. Downloaded on September 13,2026 at 07:05:03 UTC from IEEE Xplore.  Restrictions apply. 



<!-- Start of picture text -->
1 G0-GBEB8D-GBBBBP-BBBRBP-GRBBBP-BBBEBL-BRBBBD-BBBBRP-BBBB8S-BRBB8p 1 8B B88 8882338323338 3888 RBBB RBBB BI BBB BRB BRBBep<br>2 8<br>aS-_ 3S-<br>a 0.5 ) 0) ) 0) ) 0) 0) 0) @ D a 0.5<br>Ss Ss<br>ia ia‘<br>00<br>0 10 20 30 40 50 60 70 0 10 20 30 40 50 60 70<br>Number of columns Number of columns<br>80 80<br>60 PPP TL 60 Pai l<br>< esp 7 cSOPPP<br>“<br>2 HHP PATI oy? ; o) <2 “ allmmr<br>20iL sasttttelllllest 9 SP 9 © 0) 20aie iileatttttll| oo]<br>0 10 20 30 40 50 60 70 ) 10 20 30 40 50 60 70<br>Number of columns Number of columns<br>(a) (b)<br><!-- End of picture text -->



<!-- Start of picture text -->
b =n Columns b # nColumns<br>od a<br>WY/7NN 7/7\\<br>ON<br>(a) (b)<br>WZZA Message symbols of codeword 1 Parity symbols of codeword 1<br>mT Message symbols of codeword 2 Parity symbols of codeword 2<br>Message symbols of codeword 3 | Parity symbols of codeword 3<br>AWN Message symbols of codeword 4 Parity symbols of codeword 4<br><!-- End of picture text -->

/ 

/ 

/ 

835 

R _et al._ : BLIND RECONSTRUCTION OF RS ENCODER AND INTERLEAVERS OVER NOISY ENVIRONMENT 

linear independence among rows/columns of a deficient rank matrix [17]. It is because of this reason, the data matrix _S_ exhibits full rank feature irrespective of the number of columns _b_ in an erroneous environment. However, it is to be noted that this linear independence increases with the noise level. When the noise level exceeds a threshold value, the resulting received data matrix _S_ will not have any dependent columns and will behave like a random matrix. Hence, full rank will be obtained irrespective of _b_ . For example, in Fig. 2(b), the variation of rank ratio and rank values with respect to the number of columns is shown for RS _(_ 7 _,_ 3 _,_ 3 _,_ 11 _)_ considering the case when SER = 3 × 10<sup>−2</sup> . It is observed that full rank is obtained irrespective of _b_ . However, it is noticed that the dependent columns in _S_ will have less number of non-zero elements in _F_ compared to independent columns. Hence, it is intuitive that the column echelon form of deficient rank matrix over erroneous channel conditions will have less number of non-zero elements compared to the full rank matrix. In the case of full rank matrix, each element in the finite field will occur with equally likely probability [22]. Thus, the rank deficient matrix over erroneous channel conditions can be identified based on the number of non-zero elements in _F_ instead of number of non-zero columns. Therefore, we modify Algorithm 1 for erroneous scenario and RS code parameters are estimated based on normalized non-zero-mean-ratio of _F_ using Algorithm 2. The normalized non-zero-mean-ratio, which is denoted by _μ_<sup>′</sup> _(m, p, φ)_ in Algorithm 2, is the ratio of the sum of normalized mean value of the number of non-zero elements in each column to the total number of columns of _F_ . Note that the normalization is done with respect to maximum value. 

Most of the steps (i.e., step 1 to 6) in Algorithm 2 are similar to Algorithm 1. The only difference is the correct combination of [ _m, p, φ_ ], which minimizes normalized nonzero-mean-ratio _μ_<sup>′</sup> _(m, p, φ)_ , has been chosen as the estimated RS code and bit position adjustment parameters instead of identifying the parameters based on rank ratio. It is to be noted that the code polynomials share the roots of generator polynomial. Hence, we evaluate the number of roots of more than 100 code polynomials. It has been observed that in most of the cases, the number of roots for code polynomials and generator polynomial are the same though there exists few cases with different number of roots. Hence, we adopt a maximum likelihood approach to evaluate the number of roots of the generator polynomial. Therefore, by identifying the number of roots, 2 _t_ is estimated and for RS codes _n_ − _k_ = 2 _t_ . As _n_ est is already known from Algorithm 2, _k_ est is recognized from _n_ − _k_ . After estimating the number of roots of code polynomial, the generator polynomial _g(x)_ is obtained from (2). 

## III. PARAMETER ESTIMATION OF BLOCK INTERLEAVERS OVER RS CODES 

In this section, the parameter estimation of block interleavers, which include matrix and helical scan interleavers, over RS codes is discussed. A brief introduction about the interleavers is given. After that the 

**Algorithm 2:** Estimation of RS Code Parameters 

<u>(Erroneous</u> Scenario) 

**Notations:** Let us denote the mean value and normalized mean value of number of non-zero elements in _c_<sup>th</sup> column of _F_ as _σ(c, m, p, φ)_ and _σ_<sup>′</sup> _(c, m, p, φ)_ , respectively. Further, the normalized non-zero-mean-ratio is denoted as _μ_<sup>′</sup> _(m, p, φ)_ . 

**Assumptions:** _a_ ≥ _t b_ , where _t_ is a constant and the erroneous incoming bit stream is assumed to be RS encoded. 

- 1: **for** _m_ = _mmin_ : _mmax_ **do** 

|2: _p_=primpoly_(m,_<sup>′</sup> _all_<sup>′</sup>_)_;|
|---|



3: **for** _φ_ = 0 : _((_ 2<sup>_m_</sup> − 1 _)m)_ − 1 **do** 4: Shift the erroneous incoming binary data symbols by _φ_ bit positions and convert it into the respective elements of GF using _p_ ; 5: Reshape the RS encoded GF elements into a data matrix _S_ of size _a_ × _b_ , where _b_ = 2<sup>_m_</sup> − 1; 6: Convert _S_ into _F_ using finite-field Gauss elimination process; 7: Evaluate _σ(c, m, p, φ)_ , where _c_ ∈{1 _,_ 2 _, . . . , b_ }, and normalize the obtained values with respect to the maximum value; 8: Calculate _μ_<sup>′</sup> _(m, p, φ)_ , where _b μ_<sup>′</sup> _(m, p, φ)_ = <u>�</u> _<u>c</u>_ <u>=1</u><sup>_σ_′</sup> _b_<sup>_<u>(c,m,p,φ)</u>_</sup> ; **end end** 9: Obtain [ _m_ est _, p_ est _, φ_ est] = argmin _(μ_<sup>′</sup> _(m, p, φ))_ and _m,p,φ n_ est = 2<sup>_m_est</sup> − 1; 10: Identify the number of roots of generator polynomial and estimate _n_ − _k_ ; 11: Obtain _k_ est from _n_ − _k_ ; 12: Obtain the generator polynomial _g(x)_ from (2); 

parameter estimation methodologies for both the interleavers are reported. 

## _A. Block Interleavers_ 

Since block interleavers are being used in most of the communication and storage systems, we have taken the same into consideration. The operation of a matrix-based block interleaver is simple and straight forward. For neighboring symbols to encounter independent fading, a matrix-based block interleaver stores the data symbols row-wise in a matrix of size _Nr_ × _Nc_ and reads column-wise, where _Nr_ and _Nc_ denote the number of rows and columns of the matrix, respectively. An example for matrix-based block interleaver with _Nr_ = 6 and _Nc_ = 4 is shown in Fig. 4. Similarly, the helical scan interleaver stores the data symbols row-wise in a matrix of size _Nr_ × _Nc_ . However, the data symbols will be interleaved in a helical fashion according to helical array step size _d_ unlike matrix-based block interleaver and _d < Nr_ . It is to be noted that the interleaver period for block interleavers is given by _β_ = _Nr_ × _Nc_ . In Fig. 5, the helical scan interleaver operation with _Nr_ = 6, _Nc_ = 4, and _d_ = 1 is shown. 

Authorized licensed use limited to: GITAM University. Downloaded on September 13,2026 at 07:05:03 UTC from IEEE Xplore.  Restrictions apply. 

836 

IEEE TRANSACTIONS ON BROADCASTING, VOL. 64, NO. 4, DECEMBER 2018 



Fig. 4. Matrix-based block interleaver operation assuming _Nr_ = 6 and _Nc_ = 4 considering input values [1:24]. 





Fig. 5. Helical scan interleaver operation assuming _Nr_ = 6, _Nc_ = 4, and _d_ = 1 considering input values [1:24]. 





Fig. 6. Generic block diagram for interleaver parameter estimation process over RS codes considering block interleavers. 

## _B. Interleaver Parameter Estimation Process_ 

A generic block diagram is given in Fig. 6, which shows the interleaver parameter estimation process over RS codes. Here, the interleaver block follows the RS encoder to counteract the burst errors. The RS encoded and interleaved data stream is transmitted using suitable modulation scheme. After demodulation at the receiver, interleaver period _β_ along with RS code parameters (i.e., _m_ , _p(x)_ , and _n_ ) and symbol position adjustment parameter _φ_<sup>′</sup> will be estimated. The interleaver period is an intermediate parameter which is to be estimated in order to identify _Nr_ , _Nc_ , and _d_ . Subsequently, individual block interleaver parameters and symbol adjustment parameter will be estimated by de-interleaving with limited possible combinations of interleaver parameters. The code dimension _k_ and generator polynomial _g(x)_ will be estimated after de-interleaving using the estimated interleaver parameters. The receiver only knows that the incoming data is RS coded and block interleaved without knowing the code and interleaver parameters. 

## _C. Parameter Estimation Over Non-Erroneous Scenario_ 

In this section, innovative algorithms are proposed for estimating the block interleaver parameters from the RS encoded data stream. Firstly, the algorithm for estimating interleaver period (i.e., _β_ = _Nr_ × _Nc_ ) over non-erroneous scenario is proposed (refer to Algorithm 3). 

Unlike Algorithm 1, _b_ is varied from _b_ min to _b_ max in Algorithm 3. The correct combination of [ _m, p, b_ ], which minimizes the rank ratio _ρ_<sup>′</sup> _(m, p, b)_ , has been chosen as the estimated parameters as mentioned in step 9 of Algorithm 3. 

We already know that the output _n_ data symbols depend only on _k_ input symbols in the case of RS codes. Hence, _α_<sup>′</sup> · _γ_ · _n_ output symbols of _S_ in a particular row depend on _α_<sup>′</sup> · _γ_ · _k_ input symbols, where _γ_ and _α_<sup>′</sup> are integers, _α_<sup>′</sup> ≥ 1 and _γ_ ≥ 1. The message and parity symbols of _α_<sup>′</sup> · _γ_ codewords in all the rows will be aligned properly in the same column only for the case when _b_ is a multiple of _β_ , i.e., _b_ = _α_<sup>′</sup> · _β_ and _β_ is a multiple of _n_ , i.e., _β_ = _γ_ · _n_ . Because of the proper alignment similar to Fig. 3(a), there will exist linear relations between the columns of _S_ . Hence, after converting _S_ into _F_ , 

Authorized licensed use limited to: GITAM University. Downloaded on September 13,2026 at 07:05:03 UTC from IEEE Xplore.  Restrictions apply. 

R _et al._ : BLIND RECONSTRUCTION OF RS ENCODER AND INTERLEAVERS OVER NOISY ENVIRONMENT 

837 

**Algorithm 3:** Estimation of Interleaver Period (NonErroneous Scenario) 

**Notations:** The rank and rank ratio of _S_ are denoted by _ρ(m, p, b)_ and _ρ_<sup>′</sup> _(m, p, b)_ , respectively. **Assumptions:** _a_ ≥ 2 _b_ , _b_ ∈ [ _b_ min _, b_ max] and the incoming bit stream is assumed to be RS encoded and block interleaved. 

- 1: **for** _m_ = _mmin_ : _mmax_ **do** 

2: _p_ = primpoly _(m,_<sup>′</sup> _all_<sup>′</sup> _)_ ; 

- 3: **for** _b_ = _bmin_ : _bmax_ **do** 

4: Convert the incoming RS coded and block interleaved binary data symbols into the respective elements of GF using _p_ ; 5: Reshape the RS encoded GF elements into a data matrix _S_ of size _a_ × _b_ ; 6: Convert _S_ into _F_ using finite-field Gauss elimination process; 7: Compute _ρ(m, p, b)_ from the number of non-zero columns in _F_ ; 8: Compute _ρ_<sup>′</sup> _(m, p, b)_ = _ρ(m, p, b)/b_ ; 

**end** 

**end** 

9: Obtain [ _m_ est _, p_ est _, b_ est] = argmin _(ρ_<sup>′</sup> _(m, p, b))_ and _m,p,b_ 

_n_ est = 2<sup>_m_est</sup> − 1; 

estimate of interleaver period _β_ . For the case when _β_ is not a multiple of _n_ , lcm _(n_ est _, β_ est _)_ = _b_ est. Note that _β_ est or lcm _(n_ est _, β_ est _)_ = _b_ est is applicable when _ρ_<sup>′</sup> _(m_ est _, p_ est _, b_ est _)_ is the only minimum value in the search space. If there are multiple values of _b_ for which _ρ_<sup>′</sup> _(m, p, b)_ is minimum, then the difference between successive number of columns with rank deficiency gives the estimate of _β_ est or lcm _(n_ est _, β_ est _)_ . Let _b_ = _α_<sup>′</sup> · _β_ and _b_<sup>′</sup> = _(α_<sup>′</sup> + 1 _)_ · _β_ denote two successive columns with deficient rank values for the case when _β_ = _γ_ · _n_ . From _b_<sup>′</sup> − _b_ , the interleaver period _β_ is identified. Similarly, lcm _(n, β)_ is identified from _b_<sup>′</sup> − _b_ for the case when _β_ = _γ_ · _n_ and lcm _(n, β)_ = _�_ · _n_ . 

For further details regarding the rank deficiency and full rank phenomena in case of FEC codes with interleaver [16], [19], [20], [22], and [24] can be referred. 

In a nutshell, let the RS coded and block interleaved symbols are reshaped into a data matrix _S_ with _b_ columns. Assuming [ _m_ est _, p_ est _, b_ est] are estimated correctly using Algorithm 3, **if** _β_ **is a multiple of** _n_ , i.e., _β_ = _γ_ · _n_ and _b_ = _α_<sup>′</sup> · _β_ , where _γ_ and _α_<sup>′</sup> are integers, then the rank deficiency will be obtained. The deficient rank and rank ratio are, respectively, given by 



However, if _b_ = _α_<sup>′</sup> · _β_ , then full rank will be obtained. 

there will be only _α_<sup>′</sup> · _γ_ · _k_ independent columns out of _b_ columns and the rank deficiency will be observed for the case when _b_ is a multiple of _β_ . The deficient rank value is given by _α_<sup>′</sup> · _γ_ · _k_ . Similarly, if _β_ is not a multiple of _n_ , then it is expected that the rank deficiency will be observed for the case when _b_ is a multiple of lcm _(n, β)_ , i.e., _b_ = _α_<sup>′</sup> · lcm _(n, β)_ assuming lcm _(n, β)_ = _�_ · _n_ , where _�_ is an integer and _�_ ≥ 1. In Algorithm 3, the data and parity symbols of _α_<sup>′</sup> · _γ_ or _α_<sup>′</sup> · _�_ codewords in all the rows of _S_ with _b_ columns will be aligned properly in the same column for the correct combination of [ _m, p, b_ ], which in turn will lead to deficient rank. 

If _b_ = _α_<sup>′</sup> · _β_ or _b_ = _α_<sup>′</sup> · lcm _(n, β)_ , then data and parity symbols of _α_<sup>′</sup> · _γ_ or _α_<sup>′</sup> · _�_ codewords in all the rows will not be aligned properly in the same column similar to Fig. 3(b). Because of this the linear relations between the columns in _S_ will be affected and _S_ will behave like a random matrix. Since no dependent columns will be eliminated using finite field Gauss elimination process, full rank will be obtained. In Algorithm 3, the data and parity symbols of _α_<sup>′</sup> · _γ_ or _α_<sup>′</sup> · _�_ codewords in all the rows of _S_ with _b_ columns will not be aligned properly in the same column for the incorrect combination of [ _m, p, b_ ], which in turn will lead to full rank. As only correct combination of [ _m, p, b_ ] gives deficient rank, we obtain interleaver period and RS code parameters which minimize _ρ_<sup>′</sup> _(m, p, b)_ . 

The rank deficiency and full rank phenomena of RS code with block interleaver for the case when _β_ is a multiple of _n_ is also explained using another case study given in Appendix B. 

It is also inferred from Algorithm 3 that _β_ est = _b_ est for the case when _β_ is a multiple of _n_ , where _β_ est is the 

Moreover, **If** _β_ **is not a multiple of** _n_ , then rank deficiency will be obtained for the case when _b_ is a multiple of lcm _(n, β)_ , i.e., _b_ = _α_<sup>′</sup> · lcm _(n, β)_ . Assuming lcm _(n, β)_ = _�_ · _n_ , where _�_ is an integer, the deficient rank and rank ratio values are, respectively, given by 



However, if _b_ = _α_<sup>′</sup> · lcm _(n, β)_ , then full rank will be obtained. 

## _D. Parameter Estimation Over Erroneous Scenario_ 

The methodology proposed for non-erroneous scenario when applied to erroneous scenario will result in full rank irrespective of the number of columns due to erroneous symbols. Hence, Algorithm 3 is modified for erroneous scenario and _β_ or lcm _(n, β)_ is estimated based on normalized non-zero-mean-ratio of _F_ , i.e., _μ_<sup>′</sup> _(m, p, b)_ using Algorithm 4. 

It is observed from Algorithm 4 that _β_ est = _b_ est for the case when _β_ is a multiple of _n_ . For the case when _β_ is not a multiple of _n_ , lcm _(n_ est _, β_ est _)_ = _b_ est. Alternatively, _β_ est or lcm _(n_ est _, β_ est _)_ can be estimated by observing the difference between successive number of columns with lower values of _μ_<sup>′</sup> _(m, p, b)_ . After estimating _β_ est or lcm _(n_ est _, β_ est _)_ , _n_ est, _m_ est, and _p_ est, it is mandatory to estimate the number of rows and columns of block interleaver, i.e., _Nr_ and _Nc_ (for both matrix-based and helical scan block interleavers), step size for helical scan interleaver _d_ , symbol position adjustment parameter _φ_<sup>′</sup> , and code dimension _k_ of RS codes. Algorithm 5 is proposed for estimating _Nr_ , _Nc_ , _d_ , _φ_<sup>′</sup> , and _k_ . Firstly, the incoming binary data symbols are converted into respective elements 

Authorized licensed use limited to: GITAM University. Downloaded on September 13,2026 at 07:05:03 UTC from IEEE Xplore.  Restrictions apply. 

IEEE TRANSACTIONS ON BROADCASTING, VOL. 64, NO. 4, DECEMBER 2018 

838 

**Algorithm 4:** Estimation of Interleaver Period (Erroneous Scenario) 

**Notations:** Let us denote the mean value and normalized mean value of number of non-zero elements in _c_<sup>th</sup> column of _F_ as _σ(c, m, p)_ and _σ_<sup>′</sup> _(c, m, p)_ , respectively. Further, the normalized non-zero-mean-ratio is denoted as _μ_<sup>′</sup> _(m, p, b)_ . 

**Assumptions:** _a_ ≥ _t b_ , where _t_ is a constant, and the erroneous incoming bit stream is assumed to be RS encoded and block interleaved. 

- 1: **for** _m_ = _mmin_ : _mmax_ **do** 

   - 2: _p_ = primpoly _(m,_<sup>′</sup> _all_<sup>′</sup> _)_ ; 

   - 3: **for** _b_ = _bmin_ : _bmax_ **do** 

4: Convert the incoming RS coded and block interleaved binary data symbols into the respective elements of GF using _p_ ; 5: Reshape the RS encoded GF array elements into a data matrix _S_ of size _a_ × _b_ ; 6: Convert _S_ into _F_ using finite-field Gauss elimination process; 7: Evaluate _σ(c, m, p)_ , where _c_ ∈{1 _,_ 2 _, . . . , b_ }, and normalize the obtained values with respect to the maximum value; 8: Calculate normalized non-zero-mean-ratio _b μ_<sup>′</sup> _(m, p, b)_ , where _μ_<sup>′</sup> _(m, p, b)_ = <u>�</u> _<u>c</u>_ <u>=1</u><sup>_σ_</sup> _b_<sup>′</sup><sup>_<u>(c,m,p)</u>_</sup> ; 

**end** 

## **end** 

9:Obtain [ _m_ est _, p_ est _, b_ est] = argmin _(μ_<sup>′</sup> _(m, p, b))_ and _m,p,b n_ est = 2<sup>_m_est</sup> − 1; 

of _GF(_ 2<sup>_m_</sup> _)_ , where _m_ = _m_ est, using the estimated primitive polynomial _p_ est. After that the coded symbols are shifted by _φ_<sup>′</sup> symbol positions, where _φ_<sup>′</sup> is the symbol adjustment parameter, and de-interleaved with limited possible combinations of interleaver parameters, i.e., [ _Nr_<sup>′</sup><sup>_, N_</sup> _c_<sup>′]or[</sup><sup>_N_</sup> _r_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, d_]as</sup> mentioned in steps 6 and 7 of Algorithm 5. The de-interleaved symbols are reshaped into a data matrix of size _a_ × _b_ , where _b_ is fixed as a multiple of _n_ est. Using finite-field Gauss elimination process, the data matrix is converted into its column echelon form _F_ and the normalized non-zero-mean-ratio of _F_ is calculated for limited possible combinations of interleaver and synchronization parameters [ _Nr_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, φ_′]or[</sup><sup>_N_</sup> _r_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, d, φ_′]</sup> as given in steps 11 and 12. The corresponding interleaver and synchronization parameters for which the normalized nonzero-mean-ratio reaches global minimum gives the estimate of _Nr_ , _Nc_ , _d_ , and _φ_<sup>′</sup> as shown in steps 13 and 14. Finally, the code dimension is estimated from the number of roots of generator polynomial similar to Algorithm 2. 

In Algorithm 5, by fixing _b_ as a multiple of _n_ est, the block interleaver parameters are estimated successfully by searching the correct combination of [ _Nr_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, φ_′]or</sup> [ _Nr_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, d, φ_′],whichminimizesthenormalizednon-zero-</sup> mean-ratio _μ_<sup>′</sup> _(Nr_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, φ_′</sup><sup>_)_or</sup><sup>_μ_′</sup><sup>_(N_</sup> _r_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, d, φ_′</sup><sup>_)_,respectively.</sup> The reason for fixing _b_ as a multiple of _n_ est is given as follows: After de-interleaving using the correct block interleaver 

**Algorithm 5:** Estimation of _Nr_ , _Nc_ , _φ_<sup>′</sup> , _d_ , and _k_ (Erroneous Scenario) 

**Notations** : Let us denote _ζ_ est = lcm _(n_ est _, β_ est _)_ , _φ_<sup>′</sup> as the symbol position adjustment to achieve synchronization. _d_ denotes the helical array step size. Further, the normalized non-zero-mean-ratio of _F_ for matrix-based and helical scan interleavers are denoted as _μ_<sup>′</sup> _(Nr_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, φ_′</sup><sup>_)_</sup> and _μ_<sup>′</sup> _(Nr_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, d, φ_′</sup><sup>_)_,respectively.Finally,</sup><sup>_N_</sup> _r_<sup>est</sup> , _Nc_<sup>est,</sup> _d_<sup>est</sup> , _φ_ 1<sup>est</sup> denote the estimate of _Nr_ , _Nc_ , _d_ , and _φ_<sup>′</sup> . **Assumptions** : _a_ ≥ _t b_ , _φ_<sup>′</sup> ∈ [0 _, ζ_ est − 1], _d_ ∈ [1 _, Nr_<sup>′−1].</sup> It is assumed that lcm _(n, β_ est _)_ or _β_ est, _m_ est, _n_ est, and _p_ est are estimated correctly using Algorithm 4. 

1: **for** _φ_<sup>′</sup> = 0 : _ζest_ − 1 **do** 2: Convert the incoming RS coded and block interleaved binary data symbols into the respective elements of GF using _p_ est; 3: Get all possible values of _δ_<sup>′</sup> that satisfy lcm _(n_ est _, δ_<sup>′</sup> _)_ = _ζ_ est; 4: Get all possible combinations of two factors _Nr_<sup>′</sup> and _Nc_<sup>′thatsatisfy</sup><sup>_N_</sup> _r_<sup>′</sup><sup>_N_</sup> _c_<sup>′=</sup><sup>_δ_′;</sup> 5: Shift the coded and interleaved non-binary symbols by _φ_<sup>′</sup> symbol positions; 6: De-interleave using _Nr_<sup>′and</sup><sup>_N_</sup> _c_<sup>′inthecaseof</sup> matrix-based block interleaver; 7 De-interleave using _Nr_<sup>′,</sup><sup>_N_</sup> _c_<sup>′,and</sup><sup>_d_inthecaseof</sup> helical scan interleaver; 

8: Fix _b_ as a multiple of _n_ est; 

- 9: Reshape the RS encoded GF elements into a data matrix _S_ of size _a_ × _b_ ; 

10: Convert _S_ into _F_ using finite-field Gauss elimination process; 11: Evaluate _μ_<sup>′</sup> _(Nr_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, φ_′</sup><sup>_)_forallpossiblevaluesof</sup> _Nr_<sup>′and</sup><sup>_N_</sup> _c_<sup>′inthecaseofmatrixinterleaver;</sup> 12: Evaluate _μ_<sup>′</sup> _(Nr_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, d, φ_′</sup><sup>_)_forallpossiblevalues</sup> of _Nr_<sup>′,</sup><sup>_N_</sup> _c_<sup>′,and</sup><sup>_d_inthecaseofhelicalscan</sup> interleaver; 

## **end** 

13: **Matrix-based block interleaver:** Obtain [ _Nr_<sup>est</sup> _, Nc_<sup>est</sup><sup>_, φ_</sup> 1<sup>est]=argmin</sup> _r_<sup>_, N_</sup> _c_<sup>′</sup><sup>_, φ_′</sup><sup>_))_;</sup> _Nr_<sup>′</sup> _,Nc_<sup>′</sup> _,φ_<sup>′</sup><sup>_(μ_′</sup><sup>_(N_′</sup> 14: **Helical scan interleaver:** Obtain [ _Nr_<sup>est</sup> _, Nc_<sup>est</sup><sup>_, d_est</sup><sup>_, φ_</sup> 1<sup>est]=argmin</sup> _r_<sup>_, N_</sup> _c_<sup>′</sup><sup>_, d, φ_′</sup><sup>_))_;</sup> _Nr_<sup>′</sup> _,Nc_<sup>′</sup> _,d,φ_<sup>′</sup><sup>_(μ_′</sup><sup>_(N_′</sup> 

15: **Matrix-based block interleaver:** Shift _φ_ 1<sup>est</sup> symbol positions and de-interleave using _Nr_<sup>est</sup> and _Nc_<sup>est;</sup> 16: **Helical scan interleaver:** Shift _φ_ 1<sup>est</sup> symbol positions and de-interleave using _Nr_<sup>est</sup> , _Nc_<sup>est,and</sup><sup>_d_est;</sup> 17: Identify the number of roots of generator polynomial and estimate _n_ − _k_ ; 

18: Obtain _k_ est from _n_ − _k_ ; 

19: Obtain the generator polynomial _g(x)_ from (2); 

parameters, the data symbols will be RS encoded. If _b_ is fixed as a multiple of _n_ est, then the rank deficiency will be obtained for RS coded data symbols. Equivalently, the normalized non-zero-mean-ratio _μ_<sup>′</sup> _(Nr_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, φ_′</sup><sup>_)_or</sup><sup>_μ_′</sup><sup>_(N_</sup> _r_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, d, φ_′</sup><sup>_)_</sup> will be lower for rank matrix in erroneous scenario. 

Authorized licensed use limited to: GITAM University. Downloaded on September 13,2026 at 07:05:03 UTC from IEEE Xplore.  Restrictions apply. 

R _et al._ : BLIND RECONSTRUCTION OF RS ENCODER AND INTERLEAVERS OVER NOISY ENVIRONMENT 

839 



Fig. 7. Variation of _ρ_<sup>′</sup> _(m, p, φ)_ with respect to [ _m, p, φ_ ] for RS _(_ 63 _,_ 45 _,_ 6 _,_ 67 _)_ assuming 64-QAM scheme, _�_ = 6, and non-erroneous scenario. 

TABLE I SIMULATION PARAMETERS 



However, if RS encoded data symbols are de-interleaved using incorrect block interleaver parameters, it is highly impossible to obtain deficient rank value by fixing _b_ as a multiple of _n_ est due to misalignment of data and parity bits. Therefore, _μ_<sup>′</sup> _(Nr_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, φ_′</sup><sup>_)_or</sup><sup>_μ_′</sup><sup>_(N_</sup> _r_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, d, φ_′</sup><sup>_)_willbehigherforincor-</sup> rect combinations of block interleaver parameters. Thus, the correct combination of [ _Nr_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, φ_′]or[</sup><sup>_N_</sup> _r_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, d, φ_′],which</sup> minimizes _μ_<sup>′</sup> _(Nr_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, φ_′</sup><sup>_)_or</sup><sup>_μ_′</sup><sup>_(N_</sup> _r_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, d, φ_′</sup><sup>_)_,respectively,is</sup> chosen as the estimated block interleaver parameters as mentioned in steps 13 and 14 of Algorithm 5. It is also to be noted that _b_ = _ζ_ est in Algorithm 5. This is because, if _b_ = _ζ_ est, then the rank deficiency will be observed for all possible combinations of _Nr_<sup>′and</sup><sup>_N_</sup> _c_<sup>′.Hence,thenormalizednon-zero</sup> mean ratio value will be approximately same for all possible combinations, which will lead to wrong estimation of _Nr_ and _Nc_ . 

## IV. SIMULATION RESULTS AND DISCUSSIONS 

Firstly, various simulation parameters assumed in this section are listed in Table I. For instance, if the receiver starts receiving the modulated data symbols at _�_<sup>th</sup> symbol position 

of _χ_<sup>th</sup> RS code word, then time synchronization is achieved after demodulation by shifting _φ_ = _(χ m(q_ −1 _)_ +1 _)_ − _(�M_ 1 − _M_ 1 + 1 _)_ bit positions, where _M_ 1 = log2 _M_ and _q_ = 2<sup>_m_</sup> , for a system without interleaver. Further, if the receiver starts receiving the modulated data symbols at _�_<sup>th</sup> symbol position of _χ_<sup>′th</sup> interleaver block, then time synchronization is achieved after shifting _φ_<sup>′</sup> = _(χ_<sup>′</sup> _ζ_ est + 1 _)_ − _�_ symbol positions. It is to be noted that as the number of rows or _t_ increases, the accuracy of estimation improves for erroneous case. 

## _A. Simulation Results for Estimation of RS Code Parameters_ 

In Fig. 7, the variation of rank ratio _ρ_<sup>′</sup> _(m, p, φ)_ is shown with respect to [ _m, p, φ_ ] for non-erroneous scenario, where _m_ denotes the number of bits per symbol, _m_ ∈ [4 _,_ 6], _p_ denotes the integer representation of primitive polynomial, assuming RS _(_ 63 _,_ 45 _,_ 6 _,_ 67 _)_ , 64-QAM scheme (i.e., _M_ = 64 and _M_ 1 = 6), _�_ = 6, and _χ_ = 1. From the curves, it is inferred that for [ _m, p, φ_ ] = [6 _,_ 67 _,_ 348], _ρ_<sup>′</sup> _(m, p, φ)_ is minimum and _ρ_<sup>′</sup> _(m, p, φ)_ = _r_ = 0 _._ 714, which validates (3). Hence, RS code parameters _m_ est = 6, _n_ est = 63, _p_ est = 67, and _k_ est = _ρ(m, p, φ)_ = 45 are recognized correctly using Algorithm 1 for non-erroneous scenario. Moreover, the bit position adjustment to achieve time synchronization (i.e., _φ_ est = 348) is also identified successfully using Algorithm 1. 

In Fig. 8(a), the variation of normalized non-zero-meanratio _μ_<sup>′</sup> _(m, p)_ is shown with respect to [ _m, p_ ], where _m_ ∈ [3 _,_ 8], for RS _(_ 255 _,_ 127 _,_ 8 _,_ 285 _)_ considering synchronized scenario assuming 256-QAM scheme and SER=2 × 10<sup>−3</sup> . Since the coded data is synchronized, we vary _m_ and _p_ alone in Algorithm 2 to evaluate normalized non-zero-mean-ratio. From the figure, it is inferred that for [ _m, p_ ] = [8 _,_ 285], _μ_<sup>′</sup> _(m, p)_ reaches minimum compared to other possible combinations. Hence, _m_ est and _p_ est are identified successfully. From _m_ est = 8, codeword length _n_ est = 255 is recognized correctly. Further, from the number of roots of generator polynomial, _n_ est − _k_ est has been estimated. From _n_ est − _k_ est, the code dimension _k_ est = 127 has been recognized correctly. 

Similarly, the variation of _μ_<sup>′</sup> _(m, p, φ)_ with respect to [ _m, p, φ_ ], where _m_ ∈ [3 _,_ 5] and _φ_ denotes the bit position adjustment parameter, is shown in Fig. 8(b) assuming RS _(_ 31 _,_ 15 _,_ 5 _,_ 37 _)_ , 16-QAM scheme (i.e., _M_ = 16 and _M_ 1 = 4), _�_ = 2, _χ_ = 1, and SER = 10<sup>−2</sup> . From the plot, it is inferred that _μ_<sup>′</sup> _(m, p, φ)_ reaches minimum at [ _m, p, φ_ ] = [5 _,_ 37 _,_ 151]. Therefore, the RS code parameters _m_ est = 5, _n_ est = 31, and _p_ est = 37 are estimated successfully using Algorithm 2. Further, the number of roots of generator polynomial is also estimated and is given by _n_ est − _k_ est = 16. The code dimension _k_ est = 15 is recognized correctly from _n_ est − _k_ est. Finally, the adjustment of bit position to achieve synchronization (i.e., _φ_ est = 151) is also identified correctly using Algorithm 2. 

In Fig. 9(a) and 9(b), the accuracy of estimation of RS codes considering RS _(_ 15 _,_ 9 _,_ 4 _,_ 19 _)_ is given for various _M_ - QAM and _M_ -PSK schemes by varying the SNR value. It is to be noted that additive white Gaussian noise (AWGN) is considered. Here, it can be observed that as the modulation order decreases, improvement in the accuracy of estimation is observed, as expected. 

Authorized licensed use limited to: GITAM University. Downloaded on September 13,2026 at 07:05:03 UTC from IEEE Xplore.  Restrictions apply. 

IEEE TRANSACTIONS ON BROADCASTING, VOL. 64, NO. 4, DECEMBER 2018 

840 





Fig. 8. (a) Variation of normalized non-zero-mean-ratio _μ_<sup>′</sup> _(m, p)_ with [ _m, p_ ] for RS _(_ 255 _,_ 127 _,_ 8 _,_ 285 _)_ coded data symbols assuming 256-QAM scheme and SER=2 × 10<sup>−3</sup> (b) Variation of normalized non-zero-mean-ratio _μ_<sup>′</sup> _(m, p, φ)_ with [ _m, p, φ_ ] for RS _(_ 31 _,_ 15 _,_ 5 _,_ 37 _)_ coded data symbols assuming 16-QAM scheme, _�_ = 2, and SER=10<sup>−2</sup> . 





Fig. 9. (a) Accuracy of estimation of RS codes RS _(_ 15 _,_ 9 _,_ 4 _,_ 19 _)_ for different _M_ -QAM schemes by varying the average SNR value (b) Accuracy of estimation of RS codes RS _(_ 15 _,_ 9 _,_ 4 _,_ 19 _)_ for different _M_ -PSK schemes by varying the average SNR value. 

In Fig. 10(a), the accuracy of estimation of RS codes assuming _n_ = 15, _m_ = 4, and _p_ = 19 with 16-QAM scheme is given for different code dimension values by varying the SER value. From the plots, it can be observed that the accuracy of estimation of RS code parameters deteriorates with increase in the value of _k_ or _r_ . As _r_ increases, it is always difficult to classify rank-deficient and full-rank data matrices based on _μ_<sup>′</sup> _(m, p, φ)_ due to less number of dependent columns (i.e., _n_ − _k_ ). In Fig. 10(b), the accuracy of estimation plot by varying the SER value is given for different RS codes such as RS _(_ 63 _,_ 45 _,_ 6 _,_ 67 _)_ , RS _(_ 31 _,_ 23 _,_ 5 _,_ 37 _)_ , and RS _(_ 15 _,_ 11 _,_ 4 _,_ 19 _)_ for 16-QAM scheme assuming code rate _r_ ≈ 0 _._ 7. From the plots, it is inferred that the accuracy of estimation deteriorates as _n_ increases. 

## _B. Simulation Results for Estimation of Interleaver Parameters_ 

According to Algorithm 4, the variation of normalized nonzero-mean-ratio _μ_<sup>′</sup> _(m, p, b)_ with respect to [ _m, p, b_ ], where _b_ 

denotes the number of columns of data matrix _S_ , is shown in Fig. 11(a) for RS _(_ 7 _,_ 3 _,_ 3 _,_ 11 _)_ considering matrix-based block interleaver assuming interleaver period _β_ = 105, _Nr_ = 15, _Nc_ = 7, 8-PSK constellation, _�_ = 4, and SER=8 × 10<sup>−3</sup> . Firstly, from the plot it is inferred that at [ _m, p, b_ ] = [3 _,_ 11 _,_ 105], _μ_<sup>′</sup> _(m, p, b)_ reaches global minimum and hence, interleaver period _β_ est = 105 (i.e., _b_ est = 105) is estimated correctly. Moreover, the RS code parameters _m_ est = 3, _n_ est = 2<sup>3</sup> − 1 = 7, and _p_ est = 11 are also recognized successfully. Since _β_ is a multiple of _n_ , _ζ_ est = _β_ is estimated using Algorithm 4. In Fig. 11(b), the variation of normalized nonzero-mean-ratio by fixing _b_ = _n_ est is given for the same case as assumed in Fig. 11(a). According to Algorithm 5, the normalized non-zero-mean-ratio _μ_<sup>′</sup> _(Nr_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, φ_′</sup><sup>_)_is evaluated for all</sup> possible values of [ _Nr_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, φ_′].Fromthefigure,itisobserved</sup> that at [ _Nr_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, φ_′]=[15</sup><sup>_,_7</sup><sup>_,_102],</sup><sup>_μ_′</sup><sup>_(N_</sup> _r_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, φ_′</sup><sup>_)_achieves</sup> minimum. Therefore, by shifting 102 symbol positions (i.e., _(χ_<sup>′</sup> _ζ_ est + 1 _)_ − _�_ positions, where _χ_<sup>′</sup> = 1), time synchronization is achieved and with _Nr_<sup>est</sup> = 15 and _Nc_<sup>est</sup> = 7, the block interleaved data symbols can be successfully de-interleaved. 

Authorized licensed use limited to: GITAM University. Downloaded on September 13,2026 at 07:05:03 UTC from IEEE Xplore.  Restrictions apply. 

R _et al._ : BLIND RECONSTRUCTION OF RS ENCODER AND INTERLEAVERS OVER NOISY ENVIRONMENT 

841 





Fig. 10. (a) Accuracy of estimation of RS codes considering _n_ = 15, _m_ = 4, and _p_ = 19 with 16-QAM scheme for different values of code dimension _k_ . (b) Accuracy of estimation of RS codes with 16-QAM scheme for different values of codeword length _n_ . 





Fig. 11. (a) Variation of _μ_<sup>′</sup> _(m, p, b)_ with [ _m, p, b_ ] for RS _(_ 7 _,_ 3 _,_ 3 _,_ 11 _)_ and matrix-based block interleaver assuming _Nr_ = 15, _Nc_ = 7, 8-PSK scheme, _�_ = 4, and SER=8 × 10<sup>−3</sup> . (b) Variation of _μ_<sup>′</sup> _(Nr_<sup>′</sup> _, Nc_<sup>′</sup> _, φ_<sup>′</sup> _)_ with [ _Nr_<sup>′</sup> _, Nc_<sup>′</sup> _, φ_<sup>′</sup> ] for RS _(_ 7 _,_ 3 _,_ 3 _,_ 11 _)_ assuming _Nr_ = 15, _Nc_ = 7, 8-PSK scheme, _�_ = 4, and SER=8 × 10<sup>−3</sup> . 

Hence, from Fig. 11(a) and Fig. 11(b), the matrix-based block interleaver and synchronization parameters are estimated correctly. 

In Fig. 12(a), the variation of _μ_<sup>′</sup> _(m, p, b)_ with respect to [ _m, p, b_ ] is shown for RS _(_ 15 _,_ 7 _,_ 4 _,_ 19 _)_ with helical scan interleaver assuming _Nr_ = 5, _Nc_ = 2, _d_ = 4, 16-PSK constellation, and SER=10<sup>−2</sup> . From the figure, it can be observed that _μ_<sup>′</sup> _(m, p, b)_ reaches global minimum for the case when [ _m, p, b_ ] = [4 _,_ 19 _,_ 30]. Hence, _ζ_ est = lcm _(n, β)_ = 30, _m_ est = 4, _p_ est = 19, and _n_ est = 2<sup>4</sup> − 1 = 15 are estimated successfully using Algorithm 4. Since _β_ = 10 is not a multiple of _n_ = 15, _ζ_ est = lcm _(n, β)_ is recognized using Algorithm 4. Moreover, in Fig. 12(b), the variation of _μ_<sup>′</sup> _(Nr_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, d, φ_′</sup><sup>_)_withrespectto[</sup><sup>_N_</sup> _r_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, d, φ_′]is</sup> shown for the same case. From the figure, it is observed that for [ _Nr_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, d, φ_′]=[5</sup><sup>_,_2</sup><sup>_,_4</sup><sup>_,_14],</sup><sup>_μ_′</sup><sup>_(N_</sup> _r_<sup>′</sup><sup>_, N_</sup> _c_<sup>′</sup><sup>_, d, φ_′</sup><sup>_)_achieves</sup> minimum and hence, all the helical scan interleaver and synchronization parameters are successfully estimated using Algorithms 4 and 5. 

In Fig. 11(a) and Fig. 12(a), the corresponding [ _m, p, b_ ] values for which _μ_<sup>′</sup> _(m, p, b)_ reaches global minimum gives the actual RS code parameters and block interleaver period. However, in some cases, we observe local minimum points due to deficient rank values. For example, a local minimum point is observed when _b_ = 210 in Fig. 11(a) and few local minimum points are observed in Fig. 12(a) when _b_ = 60 _,_ 90 _,_ and 120. This observation is useful in validating the interleaver period. This is because, the interleaver period can also be estimated by observing the difference between successive number of columns with lower values of _μ_<sup>′</sup> _(m, p, b)_ . For example, _β_ est in Fig. 11(a) can also be identified by observing the difference between successive number of columns with lower values of _μ_<sup>′</sup> _(m, p, b)_ . 

In Fig. 13, the accuracy of estimation of block interleaver parameters over RS codes is shown by varying the SNR value considering _Nr_ = 5 and _Nc_ = 6 for different _M_ −QAM schemes. It has been noticed from the figure that as _M_ increases, the estimation accuracy deteriorates, as expected. 

Authorized licensed use limited to: GITAM University. Downloaded on September 13,2026 at 07:05:03 UTC from IEEE Xplore.  Restrictions apply. 

IEEE TRANSACTIONS ON BROADCASTING, VOL. 64, NO. 4, DECEMBER 2018 

842 





Fig. 12. (a) Variation of _μ_<sup>′</sup> _(m, p, b)_ with [ _m, p, b_ ] for RS _(_ 15 _,_ 7 _,_ 4 _,_ 19 _)_ and helical scan interleaver assuming _Nr_ = 5, _Nc_ = 2, _d_ = 4, 16-PSK scheme, _�_ = 17, and SER=10<sup>−2</sup> (b) Variation of _μ_<sup>′</sup> _(Nr_<sup>′</sup> _, Nc_<sup>′</sup> _, d, φ)_ with [ _Nr_<sup>′</sup> _, Nc_<sup>′</sup> _, d, φ_ ] for RS _(_ 15 _,_ 7 _,_ 4 _,_ 19 _)_ and helical scan interleaver assuming _Nr_ = 5, _Nc_ = 2, _d_ = 4, 16-PSK scheme, _�_ = 17, and SER=10<sup>−2</sup> . 



Fig. 13. Accuracy of estimation of block interleaver parameters over RS code RS _(_ 15 _,_ 9 _,_ 4 _,_ 19 _)_ by varying the SNR value considering _Nr_ = 5 and _Nc_ = 6 for different _M_ −QAM schemes. 

TABLE II 

COMPARISON OF PROBABILITY OF CORRECT DETECTION OF RS CODE RS _(_ 15 _,_ 7 _,_ 4 _,_ 19 _)_ 



TABLE III 

COMPARISON OF PROBABILITY OF CORRECT DETECTION OF INTERLEAVER PERIOD FOR RS CODE RS _(_ 7 _,_ 3 _,_ 3 _,_ 11 _)_ 



Fig. 14. Performance comparison of Algorithm 2 with the algorithm proposed in [4]. 

_C. Performance Comparison of Proposed Algorithms With Prior Works_ 

The performance comparison of the proposed algorithm for RS codes over erroneous scenario (i.e., Algorithm 2) with the LLR-based methodology reported in [4] is shown in Fig. 14. Here, the probability of correct detection of two RS codes namely RS _(_ 15 _,_ 7 _,_ 4 _,_ 19 _)_ and RS _(_ 31 _,_ 19 _,_ 5 _,_ 37 _)_ assuming 

16-QAM and 32-QAM schemes, respectively, are compared. It is noticed from the performance curves that the proposed algorithm outperforms the LLR-based methodology. The LLR approach proposed in [4] estimates the true RS encoder with 100% and 40% accuracy for RS _(_ 15 _,_ 7 _,_ 4 _,_ 19 _)_ when SNR ≥ 20 dB and SNR = 15 dB, respectively. On the other hand, our algorithm can successfully recognize RS code parameters with 100% accuracy when SNR ≥ 15 dB. 

The probability of correct detection of RS code RS _(_ 15 _,_ 7 _,_ 4 _,_ 19 _)_ using Algorithm 2 is also compared with the Barbier’s method [18] for different SER values 

Authorized licensed use limited to: GITAM University. Downloaded on September 13,2026 at 07:05:03 UTC from IEEE Xplore.  Restrictions apply. 

R _et al._ : BLIND RECONSTRUCTION OF RS ENCODER AND INTERLEAVERS OVER NOISY ENVIRONMENT 

843 

TABLE IV 

RS CODE RS _(_ 7 _,_ 3 _,_ 3 _,_ 11 _)_ RESHAPED INTO A DATA MATRIX _S_ OF SIZE 3 × _b_ 



in Table II. The Barbier’s method is based on recognizing potential dual-codewords and estimating the code parameters that maximize the rank of a matrix, whose rows are dual-codewords. In our algorithm, RS code parameters are identified based on deficient rank and normalized non-zeromean-ratio values. It is inferred from the tabulated values that for SER = 0 _._ 075 and SER = 0 _._ 1, improvement in the accuracy of estimation of code parameters is obtained using Algorithm 2 compared to the algorithm proposed in [18]. In Table III, the probability of correct detection of interleaver period _β_ = 21 using Algorithm 4 is compared with the interleaver period estimation algorithm proposed in [22] for different bit error rate (BER) values. From the tabulated values, improvement in the probability of correct detection of interleaver period is noticed using Algorithm 4 for all the BER values compared to the algorithm proposed in [22]. Note that the algorithm in [22] is proposed to estimate only interleaver period based on evaluating the mean or variance of number of zero elements of column echelon form _F_ crossing a particular threshold value 1 _/M_ 2, where _M_ 2 denotes number of non-binary symbols. 

Finally, the proposed algorithms after slight modification can also be extended to shortened RS codes. However, the simulation results are not provided due to space constraints. 

## V. CONCLUSION 

In this paper, the blind estimation algorithms are proposed for estimating RS code and block interleaver parameters. The proposed algorithms are based on rank deficiency and normalized non-zero-mean-ratio values for noiseless and noisy environments, respectively. The bit/symbol positioning adjustment is also integrated with the proposed code and interleaver parameter estimation algorithms to achieve time synchronization. The simulation studies show that the proposed algorithms can successfully estimate RS code and block interleaver parameters for various test cases. Further, the accuracy of estimation plots are shown for different _M_ -QAM and _M_ −PSK schemes, code dimension, and codeword length values. It has been inferred that the accuracy of parameter estimation improves with decrease in code dimension and codeword length values. Further, the lower modulation order schemes perform better then the higher modulation order schemes. It has also been noted that the proposed algorithm for noisy environment consistently outperforms the algorithms proposed in the prior works. 

## APPENDIX A 

## CASE STUDY 1: RS CODE WITHOUT INTERLEAVER 

A case study explaining the rank deficiency and full rank phenomena considering RS code RS _(_ 7 _,_ 3 _,_ 3 _,_ 11 _)_ without interleaver has been discussed for better understanding in this Appendix. Let us assume the non-binary input sequence _(t_ 1 _, t_ 2 _, t_ 3 _, t_ 4 _,_ · · · _)_ enters the systematic RS encoder RS _(_ 7 _,_ 3 _,_ 3 _,_ 11 _)_ one symbol at a time. The RS codeword corresponding to the non-binary input sequence is given by _(t_ 1 _, t_ 2 _, t_ 3 _, g_ 1 _, g_ 2 _, g_ 3 _, g_ 4 _,_ · · · _)_ , where _g_ 1, _g_ 2, _g_ 3, and _g_ 4 denote the parity symbols corresponding to the input sequence ( _t_ 1 _, t_ 2 _, t_ 3). Similarly, _g_ 5, _g_ 6, _g_ 7, and _g_ 8 denote the parity symbols corresponding to the input sequence ( _t_ 4 _, t_ 5 _, t_ 6). The RS encoded symbols are reshaped into a matrix _S_ of size _a_ × _b_ , where _b_ = 7 _,_ 10 _,_ and _,_ 14 and _a_ = 3 as shown in Table IV. From the reshaped coded data matrix, one complete codeword is noticed in all the three rows for the case when _b_ = 7. Similarly, for the case when _b_ = 14, two complete codewords are noticed. It is also observed that for both the cases, the data and parity symbols are aligned properly in the same column. For any linear block code including RS code, a codeword of length _n_ bits/symbols depend only on _k_ input message bits/symbols [17]. Therefore, _α_<sup>′</sup> _.n_ output coded bits/symbols will depend on _α_<sup>′</sup> · _k_ input message bits/symbols. Hence, after converting _S_ into _F_ through finite field Gauss elimination process, only _α_<sup>′</sup> · _k_ = 3 non-zero or independent columns will be observed for _b_ = 7 and _α_<sup>′</sup> · _k_ = 6 independent columns will be observed for _b_ = 14. It is to be noted that _α_<sup>′</sup> = 1 for _b_ = 7 and _α_<sup>′</sup> = 2 for _b_ = 14. Since the number of independent columns gives the rank of a matrix, the corresponding rank values obtained for _b_ = 7 and 14 well agree with (3) as well as Fig. 3(a). Further, it is also observed that the rank deficiency is obtained only when _b_ is a multiple of codeword length _n_ , i.e., _b_ = _α_<sup>′</sup> · _n_ . This is mainly due to proper alignment of the data and parity symbols in the same column and existence of linear relations between the columns of _S_ . 

Suppose, if _b_ = _α_<sup>′</sup> · _n_ , then it is noticed from the case when _b_ = 10 that the data and parity symbols are not properly aligned in the same column. Due to improper alignment, certain parity symbols of a particular codeword cannot be represented as a linear combination of input message symbols. For example, _g_ 5, _g_ 6, _g_ 7, and _g_ 8 in second row for _b_ = 10 case cannot be represented as a linear combination of message symbols _t_ 4, _t_ 5, and _t_ 6. Due to this improper alignment, it is also noticed from Table IV that there are no linear relations between columns in _S_ in contrast to the case when _b_ = 7 and 

Authorized licensed use limited to: GITAM University. Downloaded on September 13,2026 at 07:05:03 UTC from IEEE Xplore.  Restrictions apply. 

IEEE TRANSACTIONS ON BROADCASTING, VOL. 64, NO. 4, DECEMBER 2018 

844 

TABLE V 

RS CODE RS _(_ 7 _,_ 3 _,_ 3 _,_ 11 _)_ WITH BLOCK INTERLEAVER _Nr_ = 7 AND _Nc_ = 3 RESHAPED INTO A DATA MATRIX _S_ OF SIZE 3 × _b_ 





_b_ = 14. Hence, data matrix _S_ behaves like a random matrix, which will lead to full rank. 

_b_ = 21. Since the linear relations are not satisfied, the data matrix _S_ behaves like a random matrix. Thus, after converting _S_ into _F_ , full rank will be observed. 

## APPENDIX B 

## CASE STUDY 2: RS CODE WITH BLOCK INTERLEAVER 

In this Appendix, a case study explaining the rank deficiency and full rank phenomena considering RS code RS _(_ 7 _,_ 3 _,_ 3 _,_ 11 _)_ with block interleaver assuming _Nr_ = 7 and _Nc_ = 3 has been discussed for better understanding. The systematic RS encoded data symbols are interleaved using matrix-based block interleaver. After block interleaving, the data symbols are reshaped into a matrix _S_ of size _a_ × _b_ considering _b_ = 21 and 24 with _a_ = 3 as shown in Table V. It is to be noted that the matrix-based block interleaver operation is carried out as shown in Fig. 4. For simplicity without loss of generality only three rows of the block interleaved codewords are shown considering non-erroneous and synchronized case. From the interleaved data stream, three complete codewords are observed in all the three rows for the case when _b_ = 21. It is also observed that the data and parity symbols of three codewords in all the rows are aligned properly in the same column. We know that for RS code, a codeword of length _n_ symbols depend on _k_ information symbols. Hence, _α_<sup>′</sup> · _γ_ · _n_ output symbols should depend on _α_<sup>′</sup> · _γ_ · _k_ present input symbols. The case study in Table V is shown by considering interleaver period _β_ = _γ_ · _n_ = 21. For the case when _b_ = _α_<sup>′</sup> · _β_ = 21, we noted that _α_<sup>′</sup> = 1 and _γ_ = 3. Thus, _α_ · _γ_ · _n_ = 21 output data symbols in a particular row will depend on _α_<sup>′</sup> · _γ_ · _k_ = 9 input symbols. Otherwise, _α_ · _γ_ · _n_ data symbols will be a linear combination of _α_ · _γ_ · _k_ data symbols Since the data and parity symbols in all the rows are aligned properly in the same column as shown in Table V, the linear relation will be satisfied in all the rows. Because of that there exist linear relations between columns of _S_ . Thus, _b_ = 21 columns will be converted into _α_ · _γ_ · _k_ = 9 non-zero or independent columns through finite field Gauss elimination process. As the number of independent columns in _S_ or non-zero columns in _F_ indicates the rank of the matrix, the corresponding rank value, which is equal to 9, obtained for _b_ = 21 well agree with (4). 

However, for the case when _b_ = 24, it can be observed that the data and parity symbols are not aligned properly in the same column. Moreover, some parity symbols in the second row is moved to the first row. For example, the parity symbols _g_ 13 and _g_ 16, which is generated as a linear combination of data symbols _t_ 10, _t_ 11, and _t_ 12, are shifted to the first row. Similarly, _g_ 25 and _g_ 28, which is generated as a linear combination of _t_ 19, _t_ 20, and _t_ 21, are shifted to the second row unlike the case when 

## REFERENCES 

- [1] J. F. Ziegler, “Automatic recognition and classification of forward error correcting codes,” M.S. thesis, Dept. Elect. Comput. Eng., George Mason Univ., Fairfax, VA, USA, 2000. 

- [2] C. Choi and D. Yoon, “Enhanced blind interleaver parameters estimation algorithm for noisy environment,” _IEEE Access_ , to be published, doi: 10.1109/ACCESS.2017.2754638. 

- [3] T. Xia and H.-C. Wu, “Novel blind identification of LDPC codes using average LLR of syndrome a posteriori probability,” _IEEE Trans. Signal Process._ , vol. 62, no. 3, pp. 632–640, Feb. 2014. 

- [4] H. Zhang, H.-C. Wu, and H. Jiang, “Novel blind encoder identification of Reed-Solomon codes with low computational complexity,” in _Proc. IEEE GLOBECOM_ , Atlanta, GA, USA, 2013, pp. 3294–3299. 

- [5] R. Moosavi and E. G. Larsson, “Fast blind recognition of channel codes,” _IEEE Trans. Commun._ , vol. 62, no. 5, pp. 1393–1405, May 2014. 

- [6] M. Marazin, R. Gautier, and G. Burel, “Dual code method for blind recognition of convolutional encoder for cognitive radio receiver design,” in _Proc. IEEE GLOBECOM_ , 2009, pp. 1–6. 

- [7] M. Marazin, R. Gautier, and G. Burel, “Blind recovery of k/n rate convolutional encoders in a noisy environment,” _EURASIP J. Wireless Commun. Netw._ , vol. 2011, no. 168, pp. 1–9, 2011. 

- [8] G. L. Rosen, “Examining coding structure and redundancy in DNA,” _IEEE Eng. Med. Biol. Mag._ , vol. 25, no. 1, pp. 62–68, Jan./Feb. 2006. 

- [9] J.-P. Tillich, A. Tixier, and N. Sendrier, “Recovering the interleaver of an unknown turbo-code,” in _Proc. IEEE ISIT_ , Honolulu, HI, USA, 2014, pp. 2784–2788. 

- [10] J. Dingel and J. Hagenauer, “Parameter estimation of a convolutional encoder from noisy observations,” in _Proc. IEEE ISIT_ , Nice, France, 2007, pp. 1776–1780. 

- [11] M. Marazin, R. Gautier, and G. Burel, “Some interesting dual-code properties of convolutional encoder for standards self-recognition,” _IET Commun._ , vol. 6, no. 8, pp. 931–935, May 2012. 

- [12] Y. Zrelli, M. Marazin, E. Rannou, and R. Gautier, “Blind identification of convolutional encoder parameters over GF(2m) in the noiseless case,” in _Proc. IEEE ICCCN_ , 2011, pp. 1–5. 

- [13] Z. Jing, H. Zhiping, S. Shaojing, and Y. Shaowu, “Blind recognition of binary cyclic codes,” _EURASIP J. Wireless Commun. Netw._ , vol. 2013, no. 218, pp. 1–17, 2013. 

- [14] M. Cluzeau and M. Finiasz, “Reconstruction of punctured convolutional codes,” in _Proc. IEEE ISIT_ , Taormina, Italy, 2009, pp. 75–79. 

- [15] M. Marazin, R. Gautier, and G. Burel, “Algebraic method for blind recovery of punctured convolutional encoders from an erroneous bitstream,” _IET Signal Process._ , vol. 6, no. 2, pp. 122–131, Apr. 2012. 

- [16] Swaminathan R and A. S. Madhukumar, “Classification of error correcting codes and estimation of interleaver parameters in a noisy transmission environment,” _IEEE Trans. Broadcast._ , vol. 63, no. 3, pp. 463–478, Sep. 2017. 

- [17] Y. Zrelli, M. Marazin, R. Gautier, E. Rannou, and E. Radoi, “Blind identification of code word length for non-binary error-correcting codes in noisy transmission,” _EURASIP J. Wireless Commun. Netw._ , vol. 2015, no. 43, pp. 1–16, 2015. 

- [18] A. Zahedi and G.-R. Mohammad-Khani, “Reconstruction of a nonbinary block code from an intercepted sequence with application to Reed–Solomon codes,” _IEICE Trans. Fundam. Electron. Commun. Comput. Sci._ , vol. E95-A, no. 11, pp. 1873–1880, Nov. 2012. 

- [19] G. Sicot, S. Houcke, and J. Barbier, “Blind detection of interleaver parameters,” _Signal Process._ , vol. 89, no. 4, pp. 450–462, Apr. 2009. 

Authorized licensed use limited to: GITAM University. Downloaded on September 13,2026 at 07:05:03 UTC from IEEE Xplore.  Restrictions apply. 

845 

R _et al._ : BLIND RECONSTRUCTION OF RS ENCODER AND INTERLEAVERS OVER NOISY ENVIRONMENT 

- [20] Swaminathan R, A. S. Madhukumar, N. W. Teck, and S. C. M. Samson, “Parameter estimation of block and helical scan interleavers in the presence of bit errors,” _Digit. Signal Process._ , vol. 60, pp. 20–32, Jan. 2017. 

- [21] G. Golub and C. F. V. Loan, _Matrix Computations_ , 3rd ed. Baltimore, MD, USA: Johns Hopkins Univ. Press, 1996. 

- [22] L. Lu, K. H. Li, and Y. L. Guan, “Blind detection of interleaver parameters for non-binary coded data streams,” in _Proc. IEEE ICC_ , Dresden, Germany, 2009, pp. 1–4. 

- [23] L. Lu, K. H. Li, and Y. L. Guan, “Blind identification of convolutional interleaver parameters,” in _Proc. IEEE ICICS_ , Macau, China, 2009, pp. 1–5. 

- [24] Swaminathan R, A. S. Madhukumar, N. W. Teck, and C. M. S. See, “Parameter estimation of convolutional and helical interleavers in a noisy environment,” _IEEE Access_ , vol. 5, pp. 6151–6167, 2017. 

- [25] Y.-Q. Jia, L.-P. Li, Y.-Z. Li, and L. Gan, “Blind estimation of convolutional interleaver parameters,” in _Proc. IEEE WiCOM_ , Shanghai, China, 2012, pp. 1–4. 

- [26] S. Lin and D. J. Costello, _Error Control Coding_ , 2nd ed. Upper Saddle River, NJ, USA: Pearson Educ., 2004. 

**A. S. Madhukumar** (M’96–SM’02) received the B.Tech. degree from the College of Engineering, Trivandrum, India, the M.Tech. degree from the Cochin University of Science and Technology, India, and the Ph.D. degree from the Department of Computer Science and Engineering, Indian Institute of Technology, Madras, India. He is currently an Associate Professor with the School of Computer Engineering, Nanyang Technological University, Singapore. He was involved in communications and signal processing research with the Centre for Development of Advanced Computing (Electronics Research and Development Centre), Govt. of India and Institute for Infocomm Research (Centre for Wireless Communications), Singapore. His research interests are in the areas of cooperative and cognitive radio systems, new modulation and multiple access schemes, and other advanced signal processing algorithms for communication systems. He is involved in a number of funded research projects, organizing international conferences, and a Permanent Reviewer for many internationally reputed journals and conferences. He has published over 200 referred international conference and journal papers. 

- [27] “Digital video broadcasting (DVB); framing structure, channel coding and modulation for digital terrestrial television,” ETSI, Sophia Antipolis, France, Rep. EN 300 744 V1.6.1 (2009-01), 2009. 

- [28] C. Shin, R. W. Heath, and E. J. Powers, “Blind channel estimation for MIMO-OFDM systems,” _IEEE Trans. Veh. Technol._ , vol. 56, no. 2, pp. 670–685, Mar. 2007. 

- [29] H. H. Zeng and L. Tong, “Blind channel estimation using the secondorder statistics: Algorithms,” _IEEE Trans. Signal Process._ , vol. 45, no. 8, pp. 1919–1930, Aug. 1997. 

**Swaminathan R** received the B.Tech. degree in ECE from SASTRA University, Thanjavur, India, in 2009, the M.E. degree in communication systems from the College of Engineering Guindy, Anna University, Chennai, India, in 2011, and the Ph.D. degree from the Department of E&ECE, IIT Kharagpur, Kharagpur, India, in 2016. From 2011 to 2015, he was a Research Scholar with the Department of E&ECE, IIT Kharagpur. From 2015 to 2016, he was a Research Associate with the School of Computer Science and Engineering (SCSE), Nanyang Technological University. Since 2016, he has been a Research Fellow with SCSE. His current research interests are broadly in the performance analysis of wireless digital communication systems over fading channels, blind estimation of FEC code and interleaver parameters, cooperative communications, and free space optics communications. He was a recipient of a Gold Medal from the College of Engineering Guindy, Anna University. He has been serving as a Reviewer for internationally reputed journals and conferences. 



**Guohua Wang** received the B.Eng. degree in aircraft design engineering from Northwestern Polytechnical University, Xi’an, China, in 2003, the M.Eng. degree in electronic engineering from the Beijing University of Aeronautics and Astronautics, Beijing, China, in 2006, and the Ph.D. degree in electronic engineering from the Nanyang Technological University, Singapore, in 2010. He has been working with Sensor Array Program, TL@NTU since 2010, where he is currently a Senior Research Scientist. His research interests are in sig- 

nal processing and its applications in radar and communications, with recent focus on radar waveform diversity and design, robust beamforming, blind signal processing, and DF and wireless geolocation. 

**Ting Shang Kee** received the B.Eng. degree in computer engineering from the National University of Singapore (NUS), the M.S. degree in high performance computation for engineered system from the Singapore-MIT Alliance (NUS), and the Ph.D. degree in electrical engineering from the University of California Los Angeles, USA. He is currently working with DSO and is an Adjunct Research Scientist with TL@NTU. 



Authorized licensed use limited to: GITAM University. Downloaded on September 13,2026 at 07:05:03 UTC from IEEE Xplore.  Restrictions apply. 

