

Received February 6, 2017, accepted March 1, 2017, date of publication March 20, 2017, date of current version May 17, 2017. _Digital Object Identifier 10.1109/ACCESS.2017.2684189_ 

# Parameter Estimation of Convolutional and Helical Interleavers in a Noisy Environment 

## SWAMINATHAN R<sup>1</sup> , A. S. MADHUKUMAR<sup>1</sup> , (Senior Member, IEEE), NG WEE TECK<sup>2</sup> , AND CHONG MENG SAMSON SEE<sup>2</sup> , (Member, IEEE) 

1School of Computer Science and Engineering, Nanyang Technological University, Singapore 639798 

2Temasek Laboratories, Nanyang Technological University, Singapore 639798 

Corresponding author: Swaminathan R (sramabadran@ntu.edu.sg) 

**ABSTRACT** Forward error correction (FEC) codes followed by an interleaver play a significant role in improving the error performance of the digital systems by counteracting random and burst errors. In most of the applications, interleaver and FEC code parameters are known at the receiver to successfully deinterleave and decode the information bits. However, in certain non-cooperative applications, only partial information about the code and interleaver parameters is known. Furthermore, in cognitive radio applications, an intelligent receiver should adapt itself to the transmission parameters. Hence, there is a need to blindly estimate the FEC code and interleaver parameters in the mentioned applications from the received data stream with the availability of partial knowledge about the transmission parameters at the receiver. In this paper, a blind recognition of convolutional and helical interleaver parameters is carried out using innovative algorithms for unsynchronized, convolutionally encoded data in the presence of bit errors. In addition, the proposed algorithms also estimate the starting bit position for achieving proper synchronization. In a nutshell, it has been observed from the numerical results that the interleaver parameters have been estimated successfully over erroneous channel conditions from the proposed algorithms. Finally, the performances of the proposed algorithms for both the interleavers considering various bit error rate values have also been analyzed. 

- **INDEX TERMS** Blind recognition, convolutional interleaver, cognitive radio, forward error correction (FEC) codes, helical interleaver. 

### **I. INTRODUCTION** 

To improve the error performance of the digital systems, forward error correction (FEC) codes play a significant role in nullifying the randomly distributed errors. However, if the data is communicated over burst-error channels, then the receiver will encounter significant degradation in the symbol error probability (SEP) performance. Interleaver, which follows the FEC encoder, plays a vital role in protecting the digital communication or storage systems against the burst errors, thereby improving the reliability. Therefore, both the random and burst errors are nullified by a sequential combination of FEC encoder and interleaver. Various types of interleavers such as block interleaver, helical scan interleaver, convolutional interleaver, helical interleaver, random interleaver, etc. had been designed, analyzed, and studied in the literature. In this paper, our discussions are restricted to convolutional and helical interleavers for convolutionally encoded data. 

The accurate information about the code and interleaver parameters is critical to decode and de-interleave the received 

information symbols. However, in a non-cooperative context such as military and spectrum surveillance applications as mentioned in [1]–[3], the FEC code and interleaver parameters are either not known or only partially known at the receiver. Further, in cognitive radio applications as indicated in [4] and [5], the receiver should adapt itself to the transmission parameters. Hence, blind/semi-blind estimation is mandatory for such applications in order to successfully decode and de-interleave the received information symbols. Usually, a control channel will be used to signal the transmission parameters to the receiver in the case of adaptive modulation and coding (AMC) based systems. Thus, the blind estimation techniques at the receiver will lead to conservation of channel resources in AMC-based applications thereby improving the spectral efficiency. It is to be noted that the convolutional interleaver is prominently used in digital video broadcasting (DVB) systems [6] and possible application of helical interleaver includes interleave-division multiple access (IDMA) systems [7]. The AMC framework is 

2169-3536 
 2017 IEEE. Translations and content mining are permitted for academic research only. Personal use is also permitted, but republication/redistribution requires IEEE permission. See http://www.ieee.org/publications_standards/publications/rights/index.html for more information. 

6151 

VOLUME 5, 2017 

S. R _et al._ : Parameter Estimation of Convolutional and Helical Interleavers in a Noisy Environment 



adopted in popular DVB-S2 systems [8] and wireless sensor networks [9]. The blind estimation algorithms at the receiver will reduce the energy consumption of the sensor nodes. This is because, the sensor nodes need not frequently transmit the overhead information to indicate changes in the code and interleaver parameters. Moreover, the parameter extraction techniques are also useful to identify possible error correcting codes in the genetic code of DNA sequences [10]. Since FEC codes and interleavers are extensively used in digital storage applications, the blind estimation of parameters will provide a lot of flexibility in designing the receiver decoding system. 

The FEC code parameter estimation techniques were extensively studied in the literature. In [3], innovative algorithms for estimating the parameters of various FEC codes were proposed over non-erroneous scenario. In [4], [5], [11], and [12], the estimation of convolutional code parameters was carried out for erroneous scenario based on the dual code concept. In addition, the blind recognition of puncturing pattern was also proposed in [13] and [14] for punctured convolutional codes. But the estimation algorithms were limited to Galois field GF(2). However, the algorithms were extended to GF(2<sup>_m_</sup> ) case in [15] and [16] assuming non-binary convolutional and block codes, respectively. In [17]–[19], novel code parameter recognition techniques for low-density parity-check (LDPC) codes and convolutional codes was studied. It was observed that the proposed techniques were based on the computation of average loglikelihood ratios (LLRs) of the syndrome a posteriori probability and average likelihood difference of the parity checks. However, the LLR-based techniques are not strictly blind. This is because, a predefined set of encoders should be assumed to be known at the transmitter and receiver. The parameter estimation techniques for turbo codes based on iterative expectation-maximization and least square methods were proposed in [20] and [21], respectively. 

In the prior works reported in [1], [22], and [23], innovative algorithms for the blind recognition of block interleaver parameters were discussed. In particular, the parameter estimation of block interleaver considering Hamming block code was investigated in [1]. Furthermore, the estimation of block interleaver size was carried out for non-binary coded data streams in [22]. In [23], innovative algorithms for the parameter estimation of block interleavers, which include matrix and helical scan interleavers, from convolutionally encoded data in the presence of bit errors were proposed. There are other interleaver types such as convolutional and helical interleavers whose parameter estimation techniques were not rigorously discussed in the literature. In [24] and [25], the algorithms for blind identification of convolutional interleaver parameters such as interleaver depth and width were reported for linear block coded data. The proposed algorithm in [24] to estimate the convolutional interleaver parameters was based on recognizing the data bits of a particular codeword from the row and column indices of the data matrix. However, the delay of the received data sequence to achieve synchronization was not recovered. Moreover, the proposed 

methodology in [24] was applicable only to block coded symbols due to its code dependent features. In [25], the algorithm was proposed for non-erroneous channel conditions. In our manuscript, we propose innovative algorithms for the blind recognition of convolutional interleaver parameters based on the rank deficiency property of convolutionally encoded data symbols [4]. Further, the delay of the received data sequence is also recovered to achieve synchronization using the proposed algorithms. 

### _A. MOTIVATION_ 

The main motivations behind the proposed work are as follows: 

- In a non-cooperative scenario such as military and spectrum surveillance applications, it is always mandatory to recognize the coding and interleaving parameters at the receiver, as complete knowledge about the same may not be available for decoding and de-interleaving. 

- In the earlier works, the proposed approach for the parameter estimation of convolutional interleaver was applicable only to block coded symbols due to its code dependent features. To the best of our knowledge, the parameter estimation of convolutional interleaver under erroneous channel conditions had not been investigated for convolutionally encoded data with and without puncturing. 

- The parameter estimation was reported only for a special case assuming codeword length _n_ = _B_ × _M_ , where _B_ and _M_ denote the interleaver depth and width, respectively. 

- Finally, to the extent of our knowledge, the parameter estimation of helical interleaver had not been investigated in the prior works. 

### _B. CONTRIBUTION_ 

The main contributions of the proposed work are as follows: 

- In this paper, we assume a non-cooperative scenario, where the data symbols are encoded using convolutional codes and interleaved using convolutional or helical interleaver at the transmitter. We assume that the receiver has only a limited knowledge about the FEC codes and interleavers used at the transmitting end. 

- Therefore, we propose algorithms for the blind recognition of convolutional and helical interleaver parameters in the presence of bit errors. It is to be noted that the type of interleaver is assumed to be known at the receiver. 

- Unlike the prior works, the interleaver parameter estimation process is carried out for a generic case without any restriction on the codeword length _n_ . 

- Using the proposed algorithms, the convolutional interleaver parameters _B_ and _M_ are estimated in the presence of bit errors. In addition, the helical interleaver parameters such as the number of columns in helical array ( _C_ ), group size ( _N_ ), and helical array step size ( _d_ ) are also estimated. 

6152 

VOLUME 5, 2017 

IEEE Access 



<!-- Start of picture text -->
1<br>1<br>EncodedConvolutional stream e + 2 “ }—e i : Deinterleaved data<br>: o [ii} e<br>i B2<br>i :<br>oe<br>Interleaver De-interleaver<br><!-- End of picture text -->



<!-- Start of picture text -->
Input array Internal Array Output array<br>= Py<br>es] [fe] [2] [2 r a ce<br>re] ie] f+] fs] a] |e<br>pe} je}| [4 | rP e ]} f fe ] I es] fe](2) [2<br>fe] Le} Le 18 | ey<br><!-- End of picture text -->

S. R _et al._ : Parameter Estimation of Convolutional and Helical Interleavers in a Noisy Environment 



interleaver operation is shown using an example considering _C_ = 3, _N_ = 2, and _d_ = 1 and the output of the interleaver is also shown for input values [1 : 18]. From the figure, it is observed that the interleaver outputs few symbols which are not from the current input and it leaves few symbols in the current input without placing them at the output. The helical interleaver is different from a helical scan interleaver proposed in [23]. Unlike helical interleaver, the helical scan interleaver follows block interleaving methodology which segregates the incoming data steam into multiple blocks of size equal to _N_ row _N_ col. In contrast to the helical interleaver, the helical scan interleaver stores the incoming symbols by filling a _N_ row × _N_ col matrix row by row and outputs all the stored symbols diagonal-wise in a helical fashion according to the step size _d_ . The parameter estimation of block interleavers, which include matrix and helical scan interleavers, in the presence of bit errors has already been investigated in [23]. In this manuscript, our discussions are restricted to convolutional and helical interleavers. 

### **III. INTERLEAVER PARAMETER ESTIMATION PROCESS** 

A generic block diagram showing the necessary blocks required to carry out the parameter estimation process considering convolutional and helical interleavers is shown in Fig. 3. After the reception of convolutionally encoded data symbols, it should be reshaped into a matrix form and the resultant matrix is termed as data matrix _S_ . After that the difference between the number of columns of _S_ resulting in rank deficiency, which is termed as rank-deficiency-difference, considering a particular interleaver need to be estimated. Subsequently, the estimated rank-deficiency-difference will be given as an input parameter to the algorithms which are proposed to estimate the interleaver parameters. It is to be noted that the number of bits to be shifted for achieving proper synchronization can also be estimated using the same algorithms. Finally, after estimating all the interleaver parameters, the convolutional code parameters should be estimated 

after de-interleaving. In this manuscript, our discussions are restricted to the parameter estimation of convolutional and helical interleavers. The code parameter estimation of convolutional codes has not been discussed here and the same has already been discussed extensively in [4], [5], and [11]–[14]. 

### **IV. RANK-DEFICIENCY-DIFFERENCE ESTIMATION** 

For non-erroneous scenario, the rank-deficiency-difference of convolutional or helical interleaver is estimated using algorithm 1 (refer to next page). 

- **Algorithm 1** Rank-Deficiency-Difference Estimation **Notations:** _b_ and _a_ indicate the number of columns and rows of data matrix _S_ , respectively. The rank and rank ratio of _S_ are denoted by _ρ_ ( _S_ ) and _p_ , respectively. _ζ_ and _F_ denotes the rank-deficiency-difference and column echelon form of _S_ , respectively. 

- **Assumptions:** _a_ ≥ 2 _b_ and the data stream is assumed to be encoded using convolutional encoder and interleaved using convolutional or helical interleaver at the transmitter. 

- 1: The received data stream is reshaped into a data matrix _S_ of size _a_ × _b_ . 

- 2: Apply Gauss-Jordan elimination through pivoting (GJETP) algorithm [28] in GF(2) and convert _S_ into _F_ . 3: Compute _ρ_ ( _S_ ) from the number of non-zero columns in _F_ . 

- 4: Compute _p_ = _ρ_ ( _S_ ) _/b_ . 

- 5: Evaluate _p_ for different values of _b_ . 

- 6: Observe the difference between the successive number of columns with rank deficiency and the same gives _ζ_ . 

From algorithm 1, Gauss-Jordan elimination through pivoting (GJETP) algorithm eliminates all the dependent columns. It is also to be observed that _ζ_ = _β_ or _ζ_ = lcm( _n, β_ ) for helical interleaver, where _β_ = _C_ × _N_ , and _ζ_ = _B_ 





**FIGURE 3.** Generic block diagram for parameter estimation process of convolutional and helical interleavers. 

6154 

VOLUME 5, 2017 

S. R _et al._ : Parameter Estimation of Convolutional and Helical Interleavers in a Noisy Environment 



or _ζ_ = lcm( _n, B_ ) for convolutional interleaver. The reason for rank deficiency in the case of convolutional and helical interleavers is explained using the following propositions. 

contained within _b_ , where _χ < γ_ , then _ρ_ ( _S_ ) is given by (1). However, if _b_ = _α_ lcm( _n, B_ ), then full rank will be obtained. 

### _D. EXPLANATION_ 

### _A. CONVOLUTIONAL INTERLEAVER: PROPOSITION 1_ 

By varying _b_ , if _B_ is a multiple of _n_ , then rank deficiency will be obtained for the case when _b_ = _αB_ , where _α_ is a positive integer. The deficient rank depends on the number of complete codewords contained within _b_ . If _b_ = _αB_ and _b_ = _γ n_ , where _γ_ is a positive integer, then the interleaved stream will contain less than _γ_ complete codewords within _b_ due to the structural properties of convolutional interleaver. For instance, if there are _χ_ complete continuous codewords in all the rows, where _χ < γ_ , aligned properly in the same column, then _ρ_ ( _S_ ) is given by 



where _m_ is the memory of the convolutional encoder, _k_ denotes the code dimension of the convolutional codes. However, if _b_ = _αB_ , then full rank will be obtained. 

### _B. EXPLANATION_ 

The data and parity bits are aligned properly in the same column only for the case when _b_ is a multiple of _B_ (i.e. _b_ = _αB_ ) assuming that _B_ is a multiple of _n_ . If _χ_ complete continuous codewords in all the rows are aligned properly in the same column, then _χ n_ columns of _S_ will be converted into _χk_ + _m_ independent columns through GJETP algorithm. This is because, the output _n_ data bits depend on _k_ + _m_ bits (i.e. _k_ present and _m_ previous input bits) in the case of convolutional codes as indicated in [4] and [5]. Hence, _χn_ output data bits or _χ_ complete codewords in each row will depend on _χk_ + _m_ input bits. Due to proper alignment of the data and parity bits, there will be only _χk_ + _m_ non-zero columns after converting _S_ into _F_ , since GJETP algorithm will remove ( _χn_ )−( _χk_ + _m_ ) dependent columns. It is also to be noted that before applying GJETP algorithm, already _S_ will consist of _b_ − _χ n_ independent columns due to incomplete codewords. Therefore, if _b_ is a multiple of _B_ , then _χk_ + _m_ + _b_ − _χn_ nonzero columns out of _b_ will be observed in _F_ . Since the number of non-zero columns in _F_ or the number of independent columns in _S_ gives the rank of a matrix, _ρ_ ( _S_ ) is given by _χk_ + _m_ + _b_ − _χn_ as mentioned in (1). However, if _b_ = _αB_ , then the data and parity bits of _χ_ complete codewords will be segregated in different rows and will not be aligned properly in the same column. Due to improper alignment of data and parity bits, full rank will be obtained. 

The above phenomenon is also explained using an example in Appendix A. 

Since _B_ is not a multiple of _n_ , it is intuitive that the rank deficiency will be obtained when _b_ is a multiple of lcm( _n, B_ ). Rest of the explanation is similar to that of proposition 1. The proposition 2 for convolutional interleaver is also explained using an example in Appendix B. 

### _E. HELICAL INTERLEAVER: PROPOSITION 3_ 

Similar to convolutional interleaver, while varying _b_ , if _β_ is a multiple of _n_ (i.e. _β_ = _γ n_ ), then rank deficiency for helical interleaved data stream is obtained for the case when _b_ = _αβ_ . Therefore, if there are _χ_ complete codewords, where _χ < γ_ , contained within _b_ and if _b_ = _αβ_ , then _ρ_ ( _S_ ) is given by (1). In addition, if _β_ is not a multiple of _n_ , then rank deficiency will be obtained only for the case when _b_ = _α_ lcm( _n, β_ ). However, if _b_ = _αβ_ or _b_ = _α_ lcm( _n, β_ ), then full rank will be obtained. 

The explanation for rank deficiency in the case of helical interleaver is similar to convolutional interleaver. In addition, the above phenomenon for helical interleaver is further explained using an example in Appendix C. 

### _F. ESTIMATION OF_ **_ζ_** 

Let _b_ = _αβ_ and _b_<sup>′</sup> = ( _α_ + 1) _β_ indicate two successive columns with rank deficiency for helical interleaver. By observing _b_<sup>′</sup> − _b_ , _ζ_ = _β_ is estimated for helical interleaver considering the case when _β_ is a multiple of _n_ . For the case when _β_ is not a multiple of _n_ , _ζ_ = lcm( _n, β_ ) is estimated by observing _b_<sup>′</sup> − _b_ . Similarly, _ζ_ = _B_ or _ζ_ = lcm( _n, B_ ) for convolutional interleaver can be estimated as mentioned in Step 6 of algorithm 1 by observing _b_<sup>′</sup> − _b_ . The above three propositions based on the rank deficiency approach are applicable only for non-erroneous scenario. For erroneous case, _S_ will have full rank for all values of _b_ due to erroneous bits. It is to be noticed that the rank deficient data matrix under erroneous channel conditions will have more number of zeros compared to the full rank matrix. Therefore, the data matrix _S_ with deficient rank will be identified by evaluating the zero-mean-ratio of column echelon form _F_ , which is denoted by _µ_ ( _b_ ), and the same is given by 



where _σ_ ( _c_ ) = _<u>φa</u>_ <u>(</u> _c_ <u>)</u> indicates the mean value of number of zeros in _c_<sup>th</sup> column of _F_ and _φ_ ( _c_ ) denotes the number of zeros in _c_<sup>th</sup> column. Now _ζ_ will be estimated based on the values of _µ_ ( _b_ ) under erroneous channel conditions using algorithm 2. 

### **V. ESTIMATION OF INTERLEAVER PARAMETERS** 

### _C. CONVOLUTIONAL INTERLEAVER: PROPOSITION 2_ 

By varying _b_ , if _B_ is not a multiple of _n_ , then rank deficiency will be obtained for the case when _b_ = _α_ lcm( _n, B_ ). Assuming _b_ = _γ n_ , if there are _χ_ complete continuous codewords 

After recognizing _ζ_ , the interleaver parameters such as _B_ and _M_ for convolutional interleaver and _C_ , _N_ , and _d_ for helical interleaver should be estimated. In addition, the number of bit positions to be shifted for achieving proper synchronization 

6155 

VOLUME 5, 2017 

S. R _et al._ : Parameter Estimation of Convolutional and Helical Interleavers in a Noisy Environment 



## **Algorithm 2** Estimation of _<u>ζ</u>_ for Erroneous Case 

**Notations:** _µ_<sup>′</sup> ( _b_ ) denotes the normalized zero-mean-ratio. 

**Assumptions:** _a_ ≥ 2 _b_ and the received data stream is assumed to have bit errors. 

1: Convert _S_ into _F_ using GJETP algorithm. 

2: Evaluate _µ_ ( _b_ ) as given by (2). 3: Compute _µ_<sup>′</sup> ( _b_ ) by normalizing _µ_ ( _b_ ) with respect to the maximum value _µ_ max. Now the normalized zero-mean-ratio _µ_<sup>′</sup> ( _b_ ) is given by 



4: Observe the difference between the zero-dominant columns or the successive number of columns with higher values of _µ_<sup>′</sup> ( _b_ ) and the same gives _ζ_ for <u>erroneous case.</u> 

should also be identified in order to de-interleave the data precisely based on the estimated interleaver parameters. Let _φ_ ∈ [0 _, ζ_ −1] denotes the bit position adjustment to achieve frame synchronization. For instance, if the receiver starts receiving the data stream at _�_<sup>th</sup> bit position of _t_<sup>th</sup> interleaver block, then frame synchronization is achieved after shifting _φ_ = ( _t ζ_ +1)− _�_ bit position. Since _n_ is not known apriori, it is not possible to know whether _ζ_ = _B_ orlcm( _n, B_ ) for convolutional interleaver and _ζ_ = _β_ or lcm( _n, β_ ) for helical interleaver. Therefore, in general, we assume that _ζ_ = lcm( _n, B_ ) and _ζ_ = lcm( _n, β_ ) are, respectively, estimated for convolutional and helical interleavers. With this assumption, an algorithm for estimating the convolutional interleaver parameters along with codeword length _n_ is proposed (refer to algorithm 3). 

In algorithm 3, we de-interleave the received data stream using ( _B_<sup>′</sup> _, M_<sup>′</sup> ) convolutional interleaver by simultaneously shifting the starting bit position _φ_ of the interleaved data within 0 to _ζ_ − 1. After de-interleaving, _δ_ ( _B_<sup>′</sup> _, φ, M_<sup>′</sup> ) is computed for each possible combinations of [ _B_<sup>′</sup> _, φ, M_<sup>′</sup> ]. For the case when _B_<sup>′</sup> = _B_ , _M_<sup>′</sup> = _M_ , and synchronized bit position, _δ_ ( _B_<sup>′</sup> _, φ, M_<sup>′</sup> ) is minimum and is equal to _n_ . Further, for rest of the cases, _δ_ ( _B_<sup>′</sup> _, φ, M_<sup>′</sup> ) _> n_ . The reason is given as follows: By de-interleaving with correct interleaver and synchronization parameters, the data symbols will be convolutionally encoded. If the encoded data stream is reshaped into a matrix and if we calculate the rank of the matrix, then rank deficiency will be obtained only for the case when _b_ is a multiple of _n_ as mentioned in [4] and [5]. For erroneous case, full rank will be obtained irrespective of _b_ . Therefore, _µ_<sup>′</sup> ( _b_ ) will be evaluated for erroneous scenario. It will be observed that _µ_<sup>′</sup> ( _b_ ) will be higher when _b_ is a multiple of _n_ compared to the case when _b_ is not a multiple of _n_ . Hence, the difference between the successive number columns with higher values of _µ_<sup>′</sup> ( _b_ ) (i.e. _δ_ ( _B_<sup>′</sup> _, φ, M_<sup>′</sup> )) will be observed to be equal to _n_ . Further, if the interleaved data is de-interleaved using incorrect parameters, then the data symbols will not be 

## **Algorithm 3** Convolutional Interleaver 

**Notations:** _M_ max denotes the maximum value of interleaver width, _φ_ indicates the bit position adjustment to achieve synchronization, and _δ_ ( _B_<sup>′</sup> _, φ, M_<sup>′</sup> ) denotes the difference between the zero-dominant columns or the difference between the successive number of columns with higher values of _µ_<sup>′</sup> ( _b_ ) for convolutional interleaver; **Assumptions:** _B_<sup>′</sup> _>_ 1, _M_<sup>′</sup> ∈ [1 _, M_ max], _φ_ ∈ [0 _, ζ_ − 1], _b_ ∈ [ _b_ min _, b_ max]; **Input:** _ζ_ = lcm( _n, B_ ); **Output:** _B_<sup>est</sup> , _M_<sup>est</sup> , _φ_<sup>est</sup> and _n_<sup>est</sup> ; 1: **for** _i_ = _1:nmax_ **do** Get all possible unique values of _B_<sup>′</sup> that satisfy lcm( _i, B_<sup>′</sup> ) = _ζ_ ; 

## **end** 

2: For each possible combinations of [ _B_<sup>′</sup> _, φ, M_<sup>′</sup> ], de-interleave and evaluate _µ_<sup>′</sup> ( _b_ ) for different values of _b_ ; 3: For each possible checks, obtain _δ_ ( _B_<sup>′</sup> _, φ, M_<sup>′</sup> ); 4: [ _B_<sup>est</sup> _, φ_<sup>est</sup> _, M_<sup>est</sup> ] = argmin _B_<sup>′</sup> _,φ,M_<sup>′ (</sup><sup>_δ_(</sup><sup>_B_′</sup><sup>_, φ, M_′));</sup> 

- 5: _n_<sup>est</sup> = _δ_ ( _B_<sup>est</sup> _, φ_<sup>est</sup> _, M_<sup>est</sup> ); 

convolutionally encoded and instead, it will be again convolutionally interleaved with rearrangement of symbol positions. Hence, when de-interleaved using incorrect parameters, it will be observed that _δ_ ( _B_<sup>′</sup> _, φ, M_<sup>′</sup> ) = _ζ_ , which is usually greater than _n_ . 

Let us assume that the number of factors that satisfy lcm( _i, B_<sup>′</sup> ) = _ζ_ is equal to _R_ for convolutional interleaver. It is noticed that _M_<sup>′</sup> is varied from 1 to _M_ max and _φ_ is varied from 0 to _ζ_ − 1 in the proposed algorithm. In addition, _b_ is varied from _b_ min to _b_ max. Hence, according to algorithm 3, the number of search operations _T_ 1 required for successful estimation of convolutional interleaver parameters is given by 



Next, we propose another algorithm to estimate the convolutional interleaver parameters with reduced number of search operations (refer to algorithm 4). 

## **Algorithm 4** Convolutional Interleaver 

**Input:** _ζ_ = lcm( _n, B_ ); **Output:** _B_<sup>est</sup> , _M_<sup>est</sup> , and _φ_<sup>est</sup> ; 1: **for** _i_ = _1:nmax_ **do** Get all possible unique values of _B_<sup>′</sup> that satisfy lcm( _i, B_<sup>′</sup> ) = _ζ_ ; **end** 2: Fix _b_ = _αζ_ ; 3: De-interleave and evaluate zero-mean-ratio _µ_ ( _b_ ) by simultaneously varying the parameters [ _B_<sup>′</sup> _, φ, M_<sup>′</sup> ]; 4: [ _B_<sup>est</sup> _, φ_<sup>est</sup> _, M_<sup>est</sup> ] = argmax _B_<sup>′</sup> _,φ,M_<sup>′ (</sup><sup>_µ_(</sup><sup>_b_));</sup> 

6156 

VOLUME 5, 2017 

S. R _et al._ : Parameter Estimation of Convolutional and Helical Interleavers in a Noisy Environment 



The assumptions and notations given in algorithm 3 is also valid for algorithm 4. Since _b_ is fixed as a multiple of _ζ_ = lcm( _n, B_ ), _µ_ ( _b_ ) is maximum due to rank deficiency for _B_<sup>′</sup> = _B_ , _M_<sup>′</sup> = _M_ , and synchronized bit position. By de-interleaving with correct interleaver and synchronization parameters, the data symbols will be convolutionally encoded. We know that for convolutional codes, the rank deficiency will be obtained only for the case when _b_ is a multiple of _n_ . Since _ζ_ = lcm( _n, B_ ) is also a multiple of _n_ , rank deficiency will be observed when _b_ is fixed as a multiple of _ζ_ . Further, it has already been mentioned that _µ_ ( _b_ ) will be higher for rank deficient matrix under erroneous channel conditions. Thus, _µ_ ( _b_ ) is maximum when de-interleaved using correct interleaver parameters as mentioned in step 4 of algorithm 4. 

From algorithm 4, the number of search operations _T_ 2 required for successful estimation of convolutional interleaver parameters is given by 

The assumptions and notations given in algorithm 5 for helical interleaver is also valid for algorithm 6. Since _b_ is fixed as a multiple of _ζ_ , for _C_<sup>′</sup> = _C_ , _N_<sup>′</sup> = _N_ , _d_<sup>′</sup> = _d_ , and synchronized bit position, _µ_ ( _b_ ) is maximum due to rank deficiency and the reason for the same is similar to that of convolutional interleaver. Considering the parameter estimation algorithms for helical interleaver, let us assume that the number of possible combinations of two factors _C_<sup>′</sup> and _N_<sup>′</sup> that satisfy _C_<sup>′</sup> × _N_<sup>′</sup> =<sup>_<u>ζ</u>_</sup> _i_<sup>is equal to</sup><sup>_R_′. Similarly, the helical</sup> array step size _d_<sup>′</sup> and _φ_ are assumed to be varied from 1 to _d_ max and 0 to _ζ_ − 1, respectively. Therefore, the number of search operations _T_ 3 and _T_ 4 required for successful estimation of helical interleaver parameters based on algorithm 5 and 6 are, respectively, given by 





From the computational complexity analysis of the two algorithms given for convolutional interleaver, it can be inferred that algorithm 4 is computationally efficient compared to algorithm 3, since _T_ 1 is greater than _T_ 2. Despite the fact that algorithm 4 is computationally efficient, additional information about _n_ can also be extracted using algorithm 3. 

To estimate the helical interleaver parameters along with _n_ , algorithm 5 is proposed. 

## **Algorithm 5** Helical Interleaver 

**Notations:** _d_ max indicates the maximum value of step size _d_ and _δ_ ( _C_<sup>′</sup> _, N_<sup>′</sup> _, φ, d_<sup>′</sup> ) denotes the difference between the zero-dominant columns or the difference between the successive number of columns with higher values of _µ_<sup>′</sup> ( _b_ ) for helical interleaver; **Assumptions:** _β_ = _CN_ , _C_<sup>′</sup> _>_ 1, _N_<sup>′</sup> _>_ 1, _d_<sup>′</sup> ∈ [1 _, d_ max], _b_ ∈ [ _b_ min _, b_ max], and _φ_ ∈ [0 _, ζ_ − 1]; **Input:** _ζ_ = lcm( _n, β_ ); **Output:** _C_<sup>est</sup> , _N_<sup>est</sup> , _d_<sup>est</sup> , _φ_<sup>est</sup> , and _n_<sup>est</sup> ; 1: **for** _i_ = _1:nmax_ **do** Get all possible combinations of two factors _C_<sup>′</sup> and _N_<sup>′</sup> such that _C_<sup>′</sup> _N_<sup>′</sup> =<sup>_<u>ζ</u>_</sup> _i_ **end** 2: For each possible combinations of [ _C_<sup>′</sup> _, N_<sup>′</sup> _, φ, d_<sup>′</sup> ], de-interleave and evaluate _µ_<sup>′</sup> ( _b_ ) for different values of _b_ ; 3: For each possible checks, obtain _δ_ ( _C_<sup>′</sup> _, N_<sup>′</sup> _, φ, d_<sup>′</sup> ); 4: [ _C_<sup>est</sup> _, N_<sup>est</sup> _, φ_<sup>est</sup> _, d_<sup>est</sup> ] = argmin _C_<sup>′</sup> _,N_<sup>′</sup> _,φ,d_<sup>′(</sup><sup>_δ_(</sup><sup>_C_′</sup><sup>_, N_′</sup><sup>_, φ, d_′));</sup> 5: _n_<sup>est</sup> = _δ_ ( _C_<sup>est</sup> _, N_<sup>est</sup> _, φ_<sup>est</sup> _, d_<sup>est</sup> ); 

From algorithm 5, for the case when _C_<sup>′</sup> = _C_ , _N_<sup>′</sup> = _N_ , _d_<sup>′</sup> = _d_ , and synchronized bit position, _δ_ ( _C_<sup>′</sup> _, N_<sup>′</sup> _, φ, d_<sup>′</sup> ) is minimum and is equal to _n_ and for rest of the cases, _δ_ ( _C_<sup>′</sup> _, N_<sup>′</sup> _, φ, d_<sup>′</sup> ) _> n_ . Similar to convolutional interleaver, algorithm 6 is proposed to estimate the helical interleaver parameters with reduced number of search operations. 

## **Algorithm 6** Helical Interleaver 

**Input:** _ζ_ = lcm( _n, β_ ); 

**Output:** _C_<sup>est</sup> , _N_<sup>est</sup> , _d_<sup>est</sup> , and _φ_<sup>est</sup> ; 1: **for** _i_ = _1:nmax_ **do** Get all possible combinations of two factors _C_<sup>′</sup> and _N_<sup>′</sup> such that _C_<sup>′</sup> _N_<sup>′</sup> =<sup>_<u>ζ</u>_</sup> _i_ 

## **end** 

2: Fix _b_ = _αζ_ ; 3: De-interleave and evaluate zero-mean-ratio _µ_ ( _b_ ) by simultaneously varying the parameters [ _C_<sup>′</sup> _, N_<sup>′</sup> _, φ, d_<sup>′</sup> ]; 4: [ _C_<sup>est</sup> _, N_<sup>est</sup> _, φ_<sup>est</sup> _, d_<sup>est</sup> ] = argmax _C_<sup>′</sup> _,N_<sup>′</sup> _,φ,d_<sup>′(</sup><sup>_µ_(</sup><sup>_b_));</sup> 

As expected, algorithm 6 is computationally efficient compared to algorithm 5 in terms of the number of search operations. However, it is to be noticed that _n_ can also be identified along with interleaver parameters using algorithm 5. 

### **VI. SIMULATION RESULTS AND DISCUSSIONS** 

The convolutional encoder is defined as _C_ ( _n, k, K_ )[ _g_<sup>1</sup> 1<sup>_, . . . ,_</sup> _g_<sup>_j_</sup> _i_<sup>_, . . . , gn_</sup> _k_<sup>],where</sup><sup>_n, k,_and</sup> _K_ are defined as codeword length, code dimension, and constraint length of the convolutional codes, respectively. Further, _g_<sup>_j_</sup> _i_<sup>denotestheoctal</sup> representation of generator sequence between input _i_ and output _j_ . The present work analyzes the performance of the interleaver parameter estimation algorithms over noisy transmission environment. It is a known fact that to achieve a given quality of service (QOS), different transmission standards specify allowable BER values. We also know that convolutional interleaver is more prominently used in DVB receiver and for desirable operation of DVB receiver, the post-FEC BER requirement is 2 × 10<sup>−4</sup> [6]. Considering the allowances of coding gain, the pre-FEC BER values will be usually greater than 10<sup>−3</sup> . Hence, a safe BER value of 10<sup>−2</sup> is considered in our simulation study to account the worst case scenario. Further, the performance of the proposed 

6157 

VOLUME 5, 2017 

S. R _et al._ : Parameter Estimation of Convolutional and Helical Interleavers in a Noisy Environment 



algorithms is investigated for different BER values within the range of 5 × 10<sup>−3</sup> to 6 × 10<sup>−2</sup> . In our simulation study, we have fixed _d_ max = 5 and _M_ max = 5 for convolutional and helical interleavers, respectively, as well as _n_ max = 5. The parameter estimation algorithms are also tested successfully for different cases as listed in Table 1. 

**TABLE 1.** Test code set. 



### _A. SIMULATION RESULTS FOR CONVOLUTIONAL INTERLEAVER_ 

According to algorithm 2, the normalized zero-mean-ratio _µ_<sup>′</sup> ( _b_ ) is evaluated for different values of _b_ as shown in Fig. 4(a). The variation of _µ_<sup>′</sup> ( _b_ ) with respect to _b_ before deinterleaving is shown for convolutional interleaver assuming _C_ (3 _,_ 1 _,_ 7)[133 _,_ 165 _,_ 171], BER = 10<sup>−2</sup> , _B_ = 6, _M_ = 3, 

and _�_ = 7. From the figure, it is inferred that the difference between the zero-dominant columns or the difference between the successive number of columns with higher values of _µ_<sup>′</sup> ( _b_ ) is equal to 6. According to proposition 1, if _B_ is a multiple of _n_ , then _ζ_ = _B_ and hence, _ζ_ is identified successfully from the erroneous convolutional interleaved data. In Fig. 4(b), the variation of _µ_ ( _b_ ) is shown after deinterleaving with all possible combinations of [ _B_<sup>′</sup> _, φ, M_<sup>′</sup> ] according to algorithm 4. The possible values of _B_<sup>′</sup> that satisfy lcm( _i, B_<sup>′</sup> ) = 6, where _i_ = 1 : _n_ max, are _B_<sup>′</sup> = [2 _,_ 3 _,_ 6]. By varying _B_<sup>′</sup> along with _M_<sup>′</sup> and _φ_ , where _M_<sup>′</sup> ∈ [1 _,_ 5] and _φ_ ∈ [0 _,_ 5], it is observed that for _B_<sup>′</sup> = 6, _M_<sup>′</sup> = 3, and _φ_ = 0, _µ_ ( _b_ ) reaches maximum. Since the received data stream is already synchronized with _�_ = _t ζ_ +1, where _t_ = 1 for this case, it is not necessary to shift the bit position (i.e. _φ_ = 0). Hence, the synchronization parameter and the convolutional interleaver parameters are estimated successfully using algorithm 4. 

According to algorithm 3, for each possible combinations of [ _B_<sup>′</sup> _, φ, M_<sup>′</sup> ], the coded data symbols are de-interleaved and _µ_<sup>′</sup> ( _b_ ) is evaluated for different values of _b_ in Fig. 5. In Fig. 5(a), the variation of _µ_<sup>′</sup> ( _b_ ) with respect to _b_ after de-interleaving using correct interleaver and synchronization parameters (i.e. _B_<sup>′</sup> = 6, _M_<sup>′</sup> = 3, and _φ_ = 0) is shown. It is observed that the difference between the successive number of columns with higher values of _µ_<sup>′</sup> ( _b_ ) is equal to 3, which is the codeword length of the convolutional code assumed in this case. In Fig. 5(b), Fig. 6(a), and Fig. 6(b), the variation of _µ_<sup>′</sup> ( _b_ ) with respect to _b_ is shown by de-interleaving using incorrect possible combinations of [ _B_<sup>′</sup> _, φ, M_<sup>′</sup> ]. From the figures, it is inferred that after de-interleaving 



**FIGURE 4.** (a) Variation of **_µ_**<sup>**′**</sup> ( _b_ ) with respect to _b_ before de-interleaving for convolutional interleaver assuming _C_ (3 **_,_** 1 **_,_** 7)[133 **_,_** 165 **_,_** 171], BER **=** 10<sup>**−**2</sup> , _B_ **=** 6, _M_ **=** 3, **_�_ =** 7. (b) Variation of **_µ_** ( _b_ ) by de-interleaving using all possible combinations of [ _B_<sup>**′**</sup> **_, φ,_** _M_<sup>**′**</sup> ] assuming _C_ (3 **_,_** 1 **_,_** 7)[133 **_,_** 165 **_,_** 171], BER **=** 10<sup>**−**2</sup> , _B_ **=** 6, _M_ **=** 3, **_�_ =** 7. 

6158 

VOLUME 5, 2017 

S. R _et al._ : Parameter Estimation of Convolutional and Helical Interleavers in a Noisy Environment 





**FIGURE 5.** (a) Variation of **_µ_**<sup>**′**</sup> ( _b_ ) with respect to _b_ after de-interleaving using [ _B_<sup>**′**</sup> **_, φ,_** _M_<sup>**′**</sup> ] **=** [6 **_,_** 0 **_,_** 3] assuming _C_ (3 **_,_** 1 **_,_** 7)[133 **_,_** 165 **_,_** 171], BER **=** 10<sup>**−**2</sup> , _B_ **=** 6, _M_ **=** 3, **_�_ =** 7. (b) Variation of **_µ_**<sup>**′**</sup> ( _b_ ) with respect to _b_ after de-interleaving using [ _B_<sup>**′**</sup> **_, φ,_** _M_<sup>**′**</sup> ] **=** [6 **_,_** 2 **_,_** 3] assuming _C_ (3 **_,_** 1 **_,_** 7)[133 **_,_** 165 **_,_** 171], BER **=** 10<sup>**−**2</sup> , _B_ **=** 6, _M_ **=** 3, **_�_ =** 7. 





**FIGURE 6.** (a) Variation of **_µ_**<sup>**′**</sup> ( _b_ ) with respect to _b_ after de-interleaving using [ _B_<sup>**′**</sup> **_, φ,_** _M_<sup>**′**</sup> ] **=** [2 **_,_** 3 **_,_** 3] assuming _C_ (3 **_,_** 1 **_,_** 7)[133 **_,_** 165 **_,_** 171], BER **=** 10<sup>**−**2</sup> , _B_ **=** 6, _M_ **=** 3, **_�_ =** 7. (b) Variation of **_µ_**<sup>**′**</sup> ( _b_ ) with respect to _b_ after de-interleaving using [ _B_<sup>**′**</sup> **_, φ,_** _M_<sup>**′**</sup> ] **=** [3 **_,_** 4 **_,_** 3] assuming _C_ (3 **_,_** 1 **_,_** 7)[133 **_,_** 165 **_,_** 171], BER **=** 10<sup>**−**2</sup> , _B_ **=** 6, _M_ **=** 3, **_�_ =** 7. 

using inaccurate parameters, _δ_ ( _B_<sup>′</sup> _, φ, M_<sup>′</sup> ) is observed to be equal to _ζ_ , where _ζ_ = 6, which is greater than _n_ . Note that among 90 possible combinations of [ _B_<sup>′</sup> _, φ, M_<sup>′</sup> ], we have shown only 3 combinations. It is also observed that for the rest of the incorrect possible combinations, _δ_ ( _B_<sup>′</sup> _, φ, M_<sup>′</sup> ) = _ζ_ . Therefore, the interleaver and synchronization parameters for 

which _δ_ ( _B_<sup>′</sup> _, φ, M_<sup>′</sup> ) is minimum are _B_<sup>′</sup> = 6, _M_<sup>′</sup> = 3, and _φ_ = 0. It is also observed that the estimated parameters exactly match with the parameters successfully identified using algorithm 4 shown in Fig. 4. 

In Fig. 7(a) and Fig. 7(b), the convolutional interleaver parameter estimation is carried out based on the 

6159 

VOLUME 5, 2017 

S. R _et al._ : Parameter Estimation of Convolutional and Helical Interleavers in a Noisy Environment 





**FIGURE 7.** (a) Variation of **_µ_**<sup>**′**</sup> ( _b_ ) with respect to _b_ before de-interleaving for convolutional interleaver assuming _C_ (4 **_,_** 1 **_,_** 12)[4767 **_,_** 5723 **_,_** 6265 **_,_** 7455], _B_ **=** 5, _M_ **=** 4, BER **=** 10<sup>**−**2</sup> , and **_�_ =** 6. (b) Variation of **_µ_** ( _b_ ) after de-interleaving with all possible combinations of [ _B_<sup>**′**</sup> **_, φ,_** _M_<sup>**′**</sup> ] assuming _C_ (4 **_,_** 1 **_,_** 12)[4767 **_,_** 5723 **_,_** 6265 **_,_** 7455], BER **=** 10<sup>**−**2</sup> , _B_ **=** 5, _M_ **=** 4, and **_�_ =** 6. 

algorithms 2 and 4, respectively, with BER = 10<sup>−2</sup> assuming _C_ (4 _,_ 1 _,_ 12)[4767 _,_ 5723 _,_ 6265 _,_ 7455], _B_ = 5, _M_ = 4, _BER_ = 10<sup>−2</sup> , and _�_ = 6. From Fig. 7(a), it is observed that the difference between the successive number of columns with higher values of _µ_<sup>′</sup> ( _b_ ) is equal to 20 (i.e. lcm( _n, B_ )) according to proposition 2. Hence, _ζ_ is successfully estimated for the case when _B_ is not a multiple of _n_ . In Fig. 7(b), the variation of _µ_ ( _b_ ) is shown for all possible combinations of [ _B_<sup>′</sup> _, φ, M_<sup>′</sup> ] and it is noticed that the convolutional interleaver parameters _B_<sup>est</sup> = 5, _M_<sup>est</sup> = 4, and the number of bits to be shifted for achieving proper frame synchronization (i.e. _φ_<sup>est</sup> = 15) are estimated successfully. 

In Fig. 8(a), _µ_<sup>′</sup> ( _b_ ) is evaluated for convolutional interleaver based on algorithm 2 and the variation with respect to _b_ is shown for punctured convolutional code assuming _C_ (2 _,_ 1 _,_ 3)[5 _,_ 7], BER = 10<sup>−2</sup> , _B_ = 4, _M_ = 2, _�_ = 6, and puncturing pattern = [1;1;0;1]. Firstly, the zero-dominantcolumn difference _ζ_ as indicated in the figure is observed to be equal to 12. After puncturing using the pattern [1;1;0;1], rate<sup><u>12</u></sup> 2<sup>convolutional code will be converted into rate</sup> 3<sup>code,</sup> where punctured codeword length _np_ = 3 and punctured input bits _kp_ = 2. Therefore, _ζ_ = lcm( _np, B_ ) instead of lcm( _n, B_ ). Fig. 8(b) shows the variation of _µ_ ( _b_ ) for all possible combinations of [ _B_<sup>′</sup> _, φ, M_<sup>′</sup> ]. As expected, using algorithm 4, the convolutional interleaver parameters _B_<sup>est</sup> = 4, _M_<sup>est</sup> = 2 and synchronization parameter _φ_<sup>est</sup> = 7 are detected successfully from the punctured convolutional code. 

_B. SIMULATION RESULTS FOR HELICAL INTERLEAVER_ 

In Fig. 9(a), _µ_<sup>′</sup> ( _b_ ) for helical interleaver is computed based on algorithm 2 and the variation of _µ_<sup>′</sup> ( _b_ ) with respect to 

_b_ is shown for _C_ (2 _,_ 1 _,_ 5)[23 _,_ 35], BER = 10<sup>−2</sup> , _C_ = 3, _N_ = 2, _d_ = 5, and _�_ = 5. Since _β_ = _C_ × _N_ = 6 is a multiple of _n_ = 2, it is observed that the successive difference between the number of columns with higher values of _µ_<sup>′</sup> ( _b_ ) is equal to _β_ according to proposition 3. Therefore, _ζ_ , which is equal to _β_ for this case, is estimated correctly. In Fig. 9(b), the variation of _µ_ ( _b_ ) is shown by de-interleaving with all possible combinations of two factors _C_<sup>′</sup> and _N_<sup>′</sup> that satisfy <u>6</u> _i_<sup>as indicated in step 1 of algorithm 6. The de-interleaving is</sup> performed together with varying _d_<sup>′</sup> from 1 to 5 and _φ_ from 0 to 5. From the figure, it is observed that for _C_<sup>′</sup> = 3, _N_<sup>′</sup> = 2, _d_<sup>′</sup> = 5, and _φ_ = 2, _µ_ ( _b_ ) reaches maximum. Therefore, by shifting 2 bit positions (i.e. ( _t ζ_ + 1) − _�_ positions, where _t_ = 1), synchronization is achieved and with _C_<sup>_est_</sup> = 3, _N_<sup>_est_</sup> = 2, and _d_<sup>_est_</sup> = 5, the helical interleaved data stream can be successfully de-interleaved using algorithm 6. 

In Fig. 10(a), the variation of _µ_<sup>′</sup> ( _b_ ) with respect to _b_ after de-interleaving using correct helical interleaver and synchronization parameters (i.e. _C_<sup>′</sup> = 3, _N_<sup>′</sup> = 2, _d_<sup>′</sup> = 5, and _φ_ = 2) is shown. According to algorithm 5 proposed for helical interleaver, it is inferred from the figure that _δ_ ( _C_<sup>′</sup> _, N_<sup>′</sup> _, φ, d_<sup>′</sup> ) = _n_ , where _n_ = 2 for this case. In Fig. 10(b), the variation of _µ_<sup>′</sup> ( _b_ ) is shown by de-interleaving using incorrect parameters and it is noticed that _δ_ ( _C_<sup>′</sup> _, N_<sup>′</sup> _, φ, d_<sup>′</sup> ) = _ζ_ , where _ζ_ = 6. It is also observed that for other incorrect possible combinations, _δ_ ( _C_<sup>′</sup> _, N_<sup>′</sup> _, φ, d_<sup>′</sup> ) = _ζ_ . Hence, according to step 4 in algorithm 5, the interleaver and synchronization parameters for which _δ_ ( _C_<sup>′</sup> _, N_<sup>′</sup> _, φ, d_<sup>′</sup> ) is minimum are _C_<sup>′</sup> = 3, _N_<sup>′</sup> = 2, _d_<sup>′</sup> = 5, and _φ_ = 2. Thus, the estimated parameters exactly agree with the true helical interleaver parameters used for transmission. 

6160 

VOLUME 5, 2017 

S. R _et al._ : Parameter Estimation of Convolutional and Helical Interleavers in a Noisy Environment 





**FIGURE 8.** (a) Variation of **_µ_**<sup>**′**</sup> ( _b_ ) with respect to _b_ before de-interleaving for convolutional interleaver assuming _C_ (2 **_,_** 1 **_,_** 3)[5 **_,_** 7], BER **=** 10<sup>**−**2</sup> , _B_ **=** 4, _M_ **=** 2, **_�_ =** 6, puncturing pattern **=** [1;1;0;1]. (b) Variation of **_µ_** ( _b_ ) after de-interleaving with all possible combinations of [ _B_<sup>**′**</sup> **_, φ,_** _M_<sup>**′**</sup> ] assuming _C_ (2 **_,_** 1 **_,_** 3)[5 **_,_** 7], BER **=** 10<sup>**−**2</sup> , _B_ **=** 4, _M_ **=** 2, **_�_ =** 6, puncturing pattern **=** [1;1;0;1]. 





**FIGURE 9.** (a) Variation of **_µ_**<sup>**′**</sup> ( _b_ ) with respect to _b_ before de-interleaving for helical interleaver assuming _C_ (2 **_,_** 1 **_,_** 5)[23 **_,_** 35], BER **=** 10<sup>**−**2</sup> , _C_ **=** 3, _N_ **=** 2, _d_ **=** 5, **_�_ =** 5. (b) Variation of **_µ_** ( _b_ ) after de-interleaving using all possible combinations of [ _C_<sup>**′**</sup> **_,_** _N_<sup>**′**</sup> **_, φ,_** _d_<sup>**′**</sup> ] assuming _C_ (2 **_,_** 1 **_,_** 5)[23 **_,_** 35], BER **=** 10<sup>**−**2</sup> , _C_ **=** 3, _N_ **=** 2, _d_ **=** 5, **_�_ =** 5. 

Fig. 11(a) and Fig. 11(b) show the zero-mean-ratio plots before and after de-interleaving, respectively, for helical interleaver considering _C_ (3 _,_ 1 _,_ 11)[2353 _,_ 2671 _,_ 3175] with _C_ = 5, _N_ = 3, _d_ = 3, BER = 10<sup>−2</sup> , and _�_ = 9. Since _β_ is a multiple of _n_ , _ζ_ = _β_ according to proposition 3. It is inferred from Fig. 11(a) that _ζ_ = 15 has been identified successfully using algorithm 2. In Fig. 11(b), the variation of _µ_ ( _b_ ) is shown by de-interleaving with all possible combinations of 

two factors _C_<sup>′</sup> and _N_<sup>′</sup> that satisfy<sup><u>15</u></sup> _i_<sup>as mentioned in step 1 of</sup> algorithm 6. The de-interleaving is performed together with varying _d_<sup>′</sup> from 1 to 5 and _φ_ from 0 to 14. It is noticed from the figure that for _C_<sup>′</sup> = 5, _N_<sup>′</sup> = 3, _d_<sup>′</sup> = 3, and _φ_ = 7, _µ_ ( _b_ ) reaches maximum. Therefore, the helical interleaver parameters are estimated successfully using algorithm 6. Further, the incoming data stream is also synchronized by appropriately shifting correct number of bit positions. 

6161 

VOLUME 5, 2017 

S. R _et al._ : Parameter Estimation of Convolutional and Helical Interleavers in a Noisy Environment 





**FIGURE 10.** (a) Variation of **_µ_**<sup>**′**</sup> ( _b_ ) with respect to _b_ after de-interleaving using [ _C_<sup>**′**</sup> **_,_** _N_<sup>**′**</sup> **_, φ,_** _d_<sup>**′**</sup> ] **=** [3 **_,_** 2 **_,_** 2 **_,_** 5] assuming _C_ (2 **_,_** 1 **_,_** 5)[23 **_,_** 35], BER **=** 10<sup>**−**2</sup> , _C_ **=** 3, _N_ **=** 2, _d_ **=** 5, **_�_ =** 5. (b) Variation of **_µ_**<sup>**′**</sup> ( _b_ ) with respect to _b_ after de-interleaving using [ _C_<sup>**′**</sup> **_,_** _N_<sup>**′**</sup> **_, φ,_** _d_<sup>**′**</sup> ] **=** [2 **_,_** 3 **_,_** 2 **_,_** 3] assuming _C_ (2 **_,_** 1 **_,_** 5)[23 **_,_** 35], BER **=** 10<sup>**−**2</sup> , _C_ **=** 3, _N_ **=** 2, _d_ **=** 5, **_�_ =** 5. 





**FIGURE 11.** (a) Variation of **_µ_**<sup>**′**</sup> ( _b_ ) with respect to _b_ before de-interleaving for helical interleaver assuming _C_ (3 **_,_** 1 **_,_** 11)[2353 **_,_** 2671 **_,_** 3175], BER **=** 10<sup>**−**2</sup> , _C_ **=** 5, _N_ **=** 3, _d_ **=** 3, **_�_ =** 9. (b) Variation of **_µ_** ( _b_ ) after de-interleaving using all possible combinations of [ _C_<sup>**′**</sup> **_,_** _N_<sup>**′**</sup> **_, φ,_** _d_<sup>**′**</sup> ] assuming _C_ (3 **_,_** 1 **_,_** 11)[2353 **_,_** 2671 **_,_** 3175], BER **=** 10<sup>**−**2</sup> , _C_ **=** 5, _N_ **=** 3, _d_ **=** 3, **_�_ =** 9. 

In Fig. 12(a), the variation of _µ_<sup>′</sup> ( _b_ ) with respect to _b_ is for helical interleaver assuming punctured convolutional code _C_ (2 _,_ 1 _,_ 3)[5 _,_ 7] with puncturing pattern = [1;1;0;1;1;0], _BER_ = 10<sup>−2</sup> , _C_ = 4, _N_ = 4, _d_ = 2, _�_ = 9, _kp_ = 3, and _np_ = 4. From the figure, _ζ_ is observed to be equal to 16. Since _β_ is a multiple of _np_ , _ζ_ = _β_ has been identified correctly using algorithm 2. Fig. 12(b) shows the variation of _µ_ ( _b_ ) for all possible combinations of [ _C_<sup>′</sup> _, N_<sup>′</sup> _, φ, d_<sup>′</sup> ]. Using algorithm 6, the helical interleaver parameters 

_C_<sup>est</sup> = 4, _N_<sup>est</sup> = 4, _d_<sup>est</sup> = 2 and synchronization parameter _φ_<sup>est</sup> = 8 are detected successfully from the punctured convolutional code, since _µ_ ( _b_ ) is maximum for [ _C_<sup>′</sup> _, N_<sup>′</sup> _, φ, d_<sup>′</sup> ] = [4 _,_ 4 _,_ 8 _,_ 2]. 

### _C. ACCURACY OF ESTIMATION OF BOTH THE INTERLEAVERS_ 

In Fig. 13(a) and Fig. 13(b), the probability of correct detection of interleaver parameters is shown against 

6162 

VOLUME 5, 2017 

S. R _et al._ : Parameter Estimation of Convolutional and Helical Interleavers in a Noisy Environment 







**FIGURE 12.** (a) Variation of **_µ_**<sup>**′**</sup> ( _b_ ) with respect to _b_ for helical interleaver assuming _C_ (2 **_,_** 1 **_,_** 3)[5 **_,_** 7], BER **=** 10<sup>**−**2</sup> , _C_ **=** 4, _N_ **=** 4, _d_ **=** 2, **_�_ =** 9, puncturing pattern **=** [1;1;0;1;1;0]. (b) Variation of **_µ_** ( _b_ ) for all possible values of [ _C_<sup>**′**</sup> **_,_** _N_<sup>**′**</sup> **_, φ,_** _d_<sup>**′**</sup> ] assuming _C_ (2 **_,_** 1 **_,_** 3)[5 **_,_** 7], BER **=** 10<sup>**−**2</sup> , _C_ **=** 4, _N_ **=** 4, _d_ **=** 2, **_�_ =** 9, puncturing pattern **=** [1;1;0;1;1;0]. 





**FIGURE 13.** (a) Performance of convolutional interleaver ( _C_ (3 **_,_** 1 **_,_** 4)[13 **_,_** 15 **_,_** 17], _C_ (3 **_,_** 1 **_,_** 7)[133 **_,_** 165 **_,_** 171], _B_ **=** 3 and _M_ **=** 2). (b) Performance of helical interleaver ( _C_ (4 **_,_** 1 **_,_** 7)[133 **_,_** 171 **_,_** 117 **_,_** 165], _C_ (4 **_,_** 1 **_,_** 10)[1117 **_,_** 1365 **_,_** 1633 **_,_** 1653], _C_ **=** 4, _N_ **=** 3, and _d_ **=** 2). 

BER considering different values of _K_ for convolutional and helical interleavers, respectively. Firstly, from the figures it can be observed that as _K_ increases, the probability of estimating the interleaver parameters decreases for both the interleavers and the trend remains the same irrespective of the interleaver parameters and _r_ . Moreover, when the number of rows _a_ of data matrix _S_ increases with respect to the number of columns _b_ from _a_ = 2 × _b_ to _a_ = 10 × _b_ , the probability of detecting the correct interleaver parameters also increases as 

expected. By averaging more number of rows, the difference between the zero-dominant columns can be predicted more accurately to estimate _ζ_ without any intermediate peaks and hence, the estimation improves with increase in the data size. It is also to be noted that the estimation of _ζ_ plays a vital role in estimating the interleaver parameters. Further, as _K_ increases, the rank value associated with a particular value of _b_ also increases as mentioned in [4] and [5]. Hence, the number of dependent columns decreases, which in turn 

6163 

VOLUME 5, 2017 

S. R _et al._ : Parameter Estimation of Convolutional and Helical Interleavers in a Noisy Environment 



decreases _µ_<sup>′</sup> ( _b_ ) for erroneous case. If _µ_<sup>′</sup> ( _b_ ) is very less for a rank deficient column, then the accuracy in predicting _ζ_ or the difference between the zero-dominant columns deteriorates for higher constraint length case due to the existence of intermediate peaks. 

### **VII. CONCLUSION** 

In this paper, the parameter estimation of helical and convolutional interleavers is investigated in a noisy transmission environment considering convolutionally encoded data. A generic block diagram explaining the estimation process is given. Then algorithms for estimating the rank-deficiencydifference are proposed for non-erroneous and erroneous channel conditions. Further, based on the estimated value of rank-deficiency-difference, more algorithms are given for estimating the parameters of convolutional and helical interleavers. Using the proposed algorithms, bit position adjustment is also identified for achieving proper frame synchronization. From the numerical results, it is observed that the interleaver parameters are estimated successfully with 100% accuracy until BER of 2 × 10<sup>−2</sup> . In addition, the interleaver parameters are also correctly estimated from the punctured convolutionally encoded data. Finally, the accuracy of estimation of the proposed algorithms is shown by varying the BER values for two different values of constraint length and number of rows of the data matrix. From the performance plots, an improvement in the estimation accuracy of the interleaver parameters is observed with decrease in the constraint length and increase in the data size. 

### **APPENDIX A** 

### **CASE STUDY 1: CONVOLUTIONAL INTERLEAVER** 

In this Appendix, the reason for rank deficiency considering the case when _B_ is a multiple of _n_ as mentioned in proposition 1 for convolutional interleaver has been explained using an example. Firstly, Fig. 14 shows 



**FIGURE 14.** Variation of rank with number of columns ( _b_ ) for convolutional interleaver ( _C_ (2 **_,_** 1 **_,_** 3)[5 **_,_** 7], _B_ **=** 2, _M_ **=** 2, BER **=** 0). 

the variation of _ρ_ ( _S_ ) with _b_ for convolutional interleaver considering _C_ (2 _,_ 1 _,_ 3)[5 _,_ 7], _B_ = 2, and _M_ = 2 for non-erroneous and synchronized scenario. Note that _ρ_ ( _S_ ) is computed based on algorithm 1. Let us denote the output codewords of rate 1/2 convolutional codes corresponding to the input symbols _A, B,_ · · · _, X ,_ · · · _, a, b, c_ as _A_ 1 _A_ 2 _, B_ 1 _B_ 2 _,_ · · · _, X_ 1 _X_ 2 _,_ · · · _, a_ 1 _a_ 2 _, b_ 1 _b_ 2 _, c_ 1 _c_ 2, respectively. In Table 2, the output codewords are convolutionally interleaved and reshaped into a data matrix _S_ of size _a_ × _b_ assuming _b_ = 14, 15, and 16 with number of rows _a_ = 3. It is to be noted that the convolutional interleaving operation is carried out as shown in Fig. 1. For better understanding, we have shown only three rows. From the interleaved data stream, _χ_ = 5 complete continuous codewords (i.e. _H_ 1 _H_ 2 _, I_ 1 _I_ 2 _, J_ 1 _J_ 2 _, K_ 1 _K_ 2 _, L_ 1 _L_ 2 in the second row and _O_ 1 _O_ 2 _, P_ 1 _P_ 2 _, Q_ 1 _Q_ 2 _, R_ 1 _R_ 2 _, S_ 1 _S_ 2 in the third row) are observed. It is also noticed that all 5 complete continuous codewords are aligned properly in the same column. As _χ n_ output data bits or _χ_ codewords depend on _χk_ + _m_ input bits for convolutional codes as mentioned in [4] and [5], here, _χ_ = 5 complete continuous codewords or _χ_ × _n_ = 10 output data bits depend on 5 present and 2 previous bits. We assume _K_ = 3 for this case and _m_ = _K_ − 1 for rate 1/n convolutional codes. Therefore, when the convolutionally interleaved data matrix _S_ is converted into column echelon form _F_ through GJETP algorithm, 10 columns will be converted into 7 (i.e. _χk_ + _m_ ) non-zero columns. This is because, GJETP algorithm eliminates all the dependent columns. Moreover, it is also observed in Table 2 that there are 4 incomplete codewords which are segregated in different rows and are not aligned properly in the same column. This will result in another 4 (i.e. _b_ − _χ n_ ) non-zero columns in _F_ . Hence, after Gauss elimination process, column echelon form of _S_ will consist of 11 non-zero columns for the case when _b_ = 14. Since the number of non-zero columns in _F_ indicates the rank of a matrix, _ρ_ ( _S_ ) = _χk_ + _m_ + _b_ − _χn_ (refer to (1)) as mentioned in proposition 1. Note that the number of independent columns in _S_ or the number of non-zero columns in _F_ gives the rank of a matrix. 

In Table 2, the convolutionally interleaved data stream for the case when _b_ = 16 assuming _r_ = 21<sup>,</sup><sup>_B_=2,</sup> and _M_ = 2 is also shown considering synchronized and non-erroneous scenario. Similar to _b_ = 14 case, here, _χ_ = 6 continuous complete codewords are observed (i.e. _I_ 1 _I_ 2 _, J_ 1 _J_ 2 _, K_ 1 _K_ 2 _, L_ 1 _L_ 2 _, M_ 1 _M_ 2 _, N_ 1 _N_ 2 in the second row and _Q_ 1 _Q_ 2 _, R_ 1 _R_ 2 _, S_ 1 _S_ 2 _, T_ 1 _T_ 2 _, U_ 1 _U_ 2 _, V_ 1 _V_ 2 in the third row are aligned properly in the same column). Hence, after converting _S_ into _F_ , 12 columns (i.e. _χn_ ) will be reduced to 8 non-zero columns ( _χ k_ + _m_ ) for the case when _K_ = 3. Furthermore, there are 4 incomplete codewords (i.e. _b_ − _χn_ ) which are segregated in different rows and the same will result in 4 nonzero columns in _F_ . So totally 12 (i.e. _χk_ + _m_ + _b_ − _χn_ ) nonzero columns will be observed out of 16 in _F_ or _ρ_ ( _S_ ) = 12, which justifies (1) given in proposition 1. 

Since _b_ is a multiple of _B_ , rank deficiency is observed for the cases when _b_ = 14 and _b_ = 16. In Table 2, 

6164 

VOLUME 5, 2017 





<!-- Start of picture text -->
b=14 p4, [oT By To ey An Ty Ba TE a Fy a Gy Ea<br>| Ay [| Fo [| | Go | 4 | Ao | Ky tT to fT ey Tt Jo | My | Ko | Ny T fo TT<br>[| O1 [ Mo [ Pi [ No | Qi [| O2 [Ri [ Po | Si | Qo | 7% T Ro | Vv [ S52 [ [|<br>b=16 P4Ar [ 09 7 By fT 0 7 cy fT Ag T Dy | Bo | Ey T Co TT FT Po T Gy T Eo T my T Fo |<br>b=15 J Ai [ 0 fT By fT 0 fT cy T Ag T Dy | Bo | Fy T Co tT Fi TT Pe | Gi T Fo Tm T]<br>[ Fo oT 4 [Go tT aT Ae TK Ta a Jo My Ko TN Ta On TM TT<br>[Pi [ No [ Qi [On 7 Ri TT Po [Si [ G2 TT | Ro fT U1 T S27 Vi TT Tw TT<br>30<br>10)<br>®<br>@<br>25<br>0)<br>®<br>g X: 24 (y<br>20 n°? Y: 18<br>X: 18 7<br>av of Y:15<br>E 15 0) |<br>~ @<br>0)<br>0)<br>®@<br>1 0<br>5<br>0<br>10 12 14 16 18 20 22 24 26 28 30<br>Number of columns (b)<br><!-- End of picture text -->

|~~[4i[~~<br>b=18|~~0~~<br>|~~oTBT~~<br>|~~0ToTyAn70T~~<br>|~~Tea~~<br>|~~cy~~<br>|~~oTGy~~<br>|~~DatBTHeatFi[C~~<br>|~~t~~<br>|
|---|---|---|---|---|---|---|---|---|
|~~[4~~<br>|<br>~~Go~~<br>|<br>~~FitKel~~<br>|<br>~~|FolMatJotAi~~<br>|<br>~~No~~<br>|<br>~~fi]~~<br>|<br>~~toTPi~~<br>|<br>~~MolKit@o7TOj;fLott~~<br><br><br>|~~t~~<br>|
|<br>~~[Si~~|<br>~~Po~~|<br>~~NilTo]~~|<br>~~RiftO2tVi[S27Gif~~|<br>~~tWe~~|<br>~~M~~|<br>~~RotMi~~|<br>~~VetMI]Z2TXi[Yat~~<br>~~Tt~~<br>~~tTU~~|~~CUT~~|
|~~.4i;[~~<br>b= 24<br>|<br> ~~0 ~~<br>|<br>~~[oT Boy ~~<br><br><br>|<br> ~~0 ToT mi 4g7 oT~~<br>|<br> ~~eat~~<br>|<br> ~~ci ~~<br>|<br> ~~oT aT~~<br>|<br><br> <br> ~~Det Bit Het Fi T Cot 4 7 Got Fi 7~~<br><br>|<br>  ~~KeT 1 7 Fe |~~<br>|
|~~[Ya]~~|~~Vol~~|~~Mm~~<br>~~1]227~~|~~Xi]Yet1|YoTWi~~|~~co~~|~~[ai~~|~~X2Ter~~|~~b2|4~~<br>~~foTdi|aothi[eo|ei~~|~~22|9[42|~~|
|~~.Ai~~<br>b=20<br>|<br>~~o~~<br>|<br>~~07Bot~~<br>|<br>~~oTofTDitAgytoo~~<br>|<br>~~Bo~~<br>|<br>~~ci~~<br>|<br>~~ofTGi~~<br>|<br>        <br>~~DoTBitHetFitCotATGot~~<br>|<br>~~tTy~~<br>|
|<br><br>~~[|Ey~~<br>|<br>~~Ko~~<br>|<br>~~mTFol~~<br>|<br>~~MilJotAitNotfi~~<br>|<br>~~to~~<br>|<br>~~Pi~~<br>|<br>~~MolKit~~<br>|<br>~~Q2tOi,LotSifPotNitTat~~<br>|<br>~~TT~~<br>|
|<br>~~[Rif~~|<br>~~Oo~~|<br>~~Mi|S27~~|<br>~~QifWotMTRotMi~~|<br>~~|Vol~~|<br>~~tmT~~|<br>~~ZotXi]~~|<br>~~Vetbi|¥YoTWitec2Tai|XotU~~||





|b=12<br>|~~4;[o~~<br>|~~o~~<br>|~~4gBy ~~<br>|~~T~~<br>|~~y~~<br>|~~Ba ~~<br>|~~y~~<br><br>|~~a~~<br>|~~Tn~~<br>||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|
||<br>~~[|Gy|Fo~~<br>|<br>~~|Fi~~<br>|<br>~~|Go|mi~~<br>|<br>~~Fo~~<br>|<br>~~4~~<br>|<br>~~Ae~~<br>|<br>~~om~~<br>~~f~~<br>|<br>~~Tyof~~<br>|<br>~~TAi[m~~<br>|~~T~~<br><br>|||
||<br>~~[My|Ko~~|<br>~~|21~~|<br>~~[Mo[Ni~~|<br>~~[22~~|<br>~~Pi~~|<br>~~|No~~|<br><br>~~O1[~~|<br>~~|Po~~|<br>~~Qi[C2~~|~~TT~~<br>|~~TT~~||
|b=18|<br>~~P 4; 7~~<br>~~Oo J~~|<br>~~T 6 ~~|<br>~~7 Ap T By J~~|<br>~~T 0 ~~|<br>~~7 Dy f~~|<br>~~T Bo f~~|<br>~~T cy ~~|<br>~~T Pe ~~|<br>~~TF~~<br>~~Tf Co ~~|<br><br>~~[Gy | Fo T~~|~~T Fy ~~|~~[Go T Ay TF~~|
|b=15<br>|~~[A;|~~<br>~~oOo~~<br><br>|~~o~~<br>|~~ApTBy~~<br><br>|~~0~~<br>|~~Dy~~<br>|~~TBe~~<br>|~~Cy~~<br>|~~Pe~~<br>|~~TF~~<br>~~fTCn~~<br>|~~G,PTFo~~<br>|~~ry ~~<br>|~~TT~~<br>|
||<br> <br>~~[|Go~~<br>~~TTAy~~<br><br>|<br>~~Foo~~<br>|<br>~~4~~<br>~~|Ae~~<br>|<br>~~nT~~<br>|<br>~~Jo~~<br>|<br>~~Ky~~<br>|<br>~~Tn~~<br>|<br>~~My~~<br>|<br>~~KaTa~~<br>|<br>~~MoTOM~~<br><br>|<br>~~To ~~<br>|<br>~~TT~~<br>|
||<br>  <br>~~[Pi~~<br>~~[|No~~|<br>~~|O1~~|<br>  <br>~~TPo[Qi~~|<br>~~[O2~~|<br>~~|Si~~|~~|G2~~|~~|Ri~~|~~TS2~~|<br>~~mm[Ro~~|<br>~~TM~~<br>~~|Tm~~|<br>~~Tm~~|<br>~~|TT~~|





<!-- Start of picture text -->
30<br>@O<br>@<br>@<br>10)<br>25 Q<br>0)<br>@<br>@<br>20<br>| Q @ ] "<br>3 15 fo) X:18 0)<br>~ ~% Y: 12<br>X:12 a<br>10 0 @ Y:9a<br>|<br>5<br>0<br>10 12 14 16 18 20 22 24 26 28 30<br>Number of columns (b)<br><!-- End of picture text -->

S. R _et al._ : Parameter Estimation of Convolutional and Helical Interleavers in a Noisy Environment 



- [12] M. Marazin, R. Gautier, and G. Burel, ‘‘Some interesting dual-code properties of convolutional encoder for standards self-recognition,’’ _IET Commun._ , vol. 6, no. 8, pp. 931–935, May 2012. 

- [13] M. Cluzeau and M. Finiasz, ‘‘Reconstruction of punctured convolutional codes,’’ in _Proc. IEEE ITW_ , Oct. 2009, pp. 75–79. 

- [14] M. Marazin, R. Gautier, and G. Burel, ‘‘Algebraic method for blind recovery of punctured convolutional encoders from an erroneous bitstream,’’ _IET Signal Process._ , vol. 6, no. 2, pp. 122–131, Apr. 2012. 

- [15] Y. Zrelli, M. Marazin, E. Rannou, and R. Gautier, ‘‘Blind identification of convolutional encoder parameters over GF(2m) in the noiseless case,’’ in _Proc. 20th IEEE ICCCN_ , Aug. 2011, pp. 1–5. 

- [16] Y. Zrelli, R. Gautier, E. Rannou, M. Marazin, and E. Radoi, ‘‘Blind identification of code word length for non-binary error-correcting codes in noisy transmission,’’ _EURASIP J. Wireless Commun. Netw._ , vol. 2015, no. 43, pp. 1–16, Dec. 2015. 

- [17] T. Xia and H.-C. Wu, ‘‘Novel blind identification of LDPC codes using average LLR of syndrome a posteriori probability,’’ _IEEE Trans. Signal Process._ , vol. 62, no. 3, pp. 632–640, Feb. 2014. 

- [18] R. Moosavi and E. G. Larsson, ‘‘Fast blind recognition of channel codes,’’ _IEEE Trans. Commun._ , vol. 62, no. 5, pp. 1393–1405, May 2014. 

- [19] P. Yu, H. Peng, and J. Li, ‘‘On blind recognition of channel codes within a candidate set,’’ _IEEE Commun. Lett._ , vol. 20, no. 4, pp. 736–739, Apr. 2016. 



A. S. MADHUKUMAR (SM’16) received the B.Tech. degree from the College of Engineering, Trivandrum, India, the M.Tech. degree from the Cochin University of Science and Technology, India, and the Ph.D. degree from the Department of Computer Science and Engineering, IIT Madras, Chennai, India. He is currently an Associate Professor with the School of Computer Engineering, Nanyang Technological University, Singapore. He was involved in communications and signal processing research with the Centre for Development of Advanced Computing (Electronics R&D Centre), Government of India, and the Centre for Wireless Communications, Institute for Infocomm Research, Singapore. His research interests are in the areas of cooperative and cognitive radio systems, new modulation and multiple access schemes, and other advanced signal processing algorithms for communication systems. He is involved in a number of funded research projects, organizing international conferences, and is a Reviewer for many internationally reputed journals and conferences. He has authored over 200 referred international conference and journal papers. 

- [20] Y. G. Debessu, H.-C. Wu, and H. Jiang, ‘‘Novel blind encoder parameter estimation for turbo codes,’’ _IEEE Commun. Lett._ , vol. 16, no. 12, pp. 1917–1920, Dec. 2012. 

- [21] P. Yu, J. Li, and H. Peng, ‘‘A least square method for parameter estimation of rsc sub-codes of turbo codes,’’ _IEEE Commun. Lett._ , vol. 18, no. 4, pp. 644–647, Apr. 2014. 

- [22] L. Lu, K. H. Li, and Y. L. Guan, ‘‘Blind detection of interleaver parameters for non-binary coded data streams,’’ in _Proc. IEEE ICC_ , Jun. 2009, pp. 1–4. 

- [23] R. Swaminathan, A. S. Madhukumar, W. T. Ng, and C. M. S. See, ‘‘Parameter estimation of block and helical scan interleavers in the presence of bit errors,’’ _Digit. Signal Process._ , vol. 60, pp. 20–32, Jan. 2017. 

- [24] L. Lu, K. H. Li, and Y. L. Guan, ‘‘Blind identification of convolutional interleaver parameters,’’ in _Proc. 7th IEEE ICICS_ , Dec. 2009, pp. 1–5. 

- [25] Y.-Q. Jia, L.-P. Li, Y.-Z. Li, and L. Gan, ‘‘Blind estimation of convolutional interleaver parameters,’’ in _Proc. 8th IEEE WiCOM_ , Sep. 2012, pp. 1–4. 



NG WEE TECK received the B.Eng. and Ph.D. degrees from the School of Electrical and Electronic Engineering, Nanyang Technological University (NTU), Singapore, in 2001 and 2005, respectively, specialising in communication theory. He was with the Centre for Strategic Infocomm Technologies, Singapore, from 2004 to 2007. He is currently with DSO National Laboratories, Singapore. He has been adjunct to Temasek Labs, NTU, as a Senior Research Scientist, since 2008. 

- [26] B. Sklar, _Digital Communications Fundamentals and Applications_ , 2nd ed. Englewood Cliffs, NJ, USA: Prentice-Hall, 2001. 

- [27] _Helical Interleaver_ , accessed on Apr. 5, 2017. [Online]. Available: http://www.mathworks.com/help/comm/ref/helicalinterleaver.html 

- [28] G. Golub and C. V. Loan, _Matrix Computations_ , 3rd ed. Baltimore, MD, USA: Johns Hopkins Univ. Press, 1996. 

SWAMINATHAN R received the B.Tech. degree in ECE from SASTRA University, Thanjavur, India, in 2009, the M.E. degree in communication systems from the College of Engineering Guindy, Anna University, Chennai, India, in 2011, and the Ph.D. degree from the Department of E&ECE, IIT Kharagpur, Kharagpur, India, in 2016. From 2011 to 2015, he was a Research Scholar with the Department of E&ECE, IIT Kharagpur. From 2015 to 2016, he was a Research Associate with the School of Computer Science and Engineering (SCSE), Nanyang Technological University. Since 2016, he has been a Research Fellow with SCSE. His current research interests are broadly in the performance analysis of wireless digital communication systems over fading channels, blind estimation of FEC code and interleaver parameters, cooperative communications, full-duplex relaying, energy harvesting communications, and visible light communications. He received the gold medal from the College of Engineering Guindy, Anna University. Furthermore, he has been serving as a Reviewer for internationally reputed journals and conferences. 





CHONG MENG SAMSON SEE (M’92) received the Diploma degree (Hons.) in electronics and communications engineering from Singapore Polytechnic in 1988, and the M.Sc. degree in digital communication systems and the Ph.D. degree in electrical engineering from the Loughborough University of Technology, Loughborough, U.K., in 1991 and 1999, respectively. Since 1992, he has been with DSO National Laboratories, Singapore, where he is currently a Distinguished Member of the Technical Staff and leading a team in the research and development of advanced array signal processing systems and algorithms. He also holds an adjunct appointment with Temasek Laboratories, Nanyang Technological University, as a Principal Research Scientist. He played a key role in the research and development of statistical and array signal processing for defence applications. In recognition of his contributions to defence R&D, he received the Defence Technology Prize 2015 Individual R&D Award and the Defence Technology Prize 2014 Engineering Award. He has two issued patents on direction finding. His research interests include the area of statistical and array signal processing, communications, and bioinspired systems. He is currently a member of the IEEE Sensor Array and Multichannel Signal Processing Technical Committee. He was an Associate Editor of the IEEE TRANSACTIONS ON SIGNAL PROCESSING. 

6167 

VOLUME 5, 2017 

