_Digital Object Identifier 10.1109/ACCESS.2020.3041795_ 



Received November 2, 2020, accepted November 27, 2020, date of publication December 1, 2020, date of current version December 15, 2020. 

# Blind Interleaver Parameter Estimation From Scant Data 

## MINGYU JANG , GEUNBAE KIM , DONGYEONG KIM , AND DONGWEON YOON 

Department of Electronic Engineering, Hanyang University, Seoul 04763, South Korea 

Corresponding author: Dongweon Yoon (dwyoon@hanyang.ac.kr) 

This work was supported by the Research Fund of the Signal Intelligence Research Center supervised by the Defense Acquisition Program Administration and Agency for Defense Development of Korea. 

- **ABSTRACT** A method for blind estimation of interleaver parameter was recently reported which made additional data from a limited amount of received data. However, the process of making additional data creates undesirable linearity which degrades estimation performance. Promise for improved estimation therefore lies in enhancing blind estimation of interleaver parameter without making additional data. In this paper, we propose an improved method to blindly estimate interleaver parameter under the condition of scant data. We first generate a matrix by using the received data. From this matrix we then make square submatrices and obtain their rank deficiency distribution. Finally, we estimate the interleaver parameter by comparing the rank deficiency distribution of the square submatrices and that of random binary matrices. Through computer simulations, we validate the proposed method in terms of detection probability and the number of false alarms. Simulation results show that the proposed method works better than the conventional method given scarce received data. 

**INDEX TERMS** Blind detection, non-cooperative context, remote sensing, spectrum surveillance. 

### **I. INTRODUCTION** 

In non-cooperative contexts, a receiver cannot identify any information from the received data because the receiver lacks all information about transmission parameters. To recover information in a non-cooperative context, the receiver has to blindly estimate communication parameters by using only the received data. It is an extensive work requiring much effort to estimate even a single communication parameter. Therefore, blind estimation of communication parameters has been researched separately: source coding [1]–[5], channel coding [6]–[11], interleaving [12]–[23], spreading sequence [24]–[26], scrambling [27]–[29], and modulation [30]–[38]. In this paper, we focus on the blind estimation of interleaver parameter. 

Interleaving along with channel coding is essential to establish reliable communication performance because it enables transmitted signals to better withstand the effects of various channel impairments [39]–[43]. Blind estimation of interleaver parameter has been researched extensively [12]–[23]. Reference [12] estimated block interleaver 

The associate editor coordinating the review of this manuscript and approving it for publication was Marco Martalo . 

parameter using the rank of matrix composed of received data for noiseless channels and [13] extended the estimation method to noisy channels by using Gauss-Jordan elimination through pivoting. Further, [14]–[19] estimated various types of interleavers by using the number of ones or zeros in each row (or column). Reference [14] estimated helical scan interleaver for block channel coded data. Regarding convolutional channel coded data, [15] estimated block and helical scan interleavers, and [16] estimated convolutional and helical interleavers. Further, [17] jointly recognized the type of channel codes and interleaver parameters, and [18] jointly estimated Reed-Solomon code and block interleaver parameters. Recently, [19] proposed a blind estimation method of a convolutional interleaver with denoising algorithm. 

Instead of using the number of ones or zeros in each row (or column), [20]–[22] proposed improved blind estimation methods based on the rank deficiencies of the square matrices generated from the received data: [20] estimated interleaver parameter by choosing vectors having fewer errors, [21] used binomial distribution to compare rank deficiency distributions, and [22] proposed an improved estimation method which can be effectively applied to more severe channel conditions. The estimation methods in [12]–[22] assumed 

This work is licensed under a Creative Commons Attribution 4.0 License. For more information, see https://creativecommons.org/licenses/by/4.0/ 

217282 

VOLUME 8, 2020 

M. Jang _et al._ : Blind Interleaver Parameter Estimation From Scant Data 



a volume of received data sufficient for the blind estimation of interleaver parameter. Given scant received data, the conventional methods become infeasible or have degraded estimation performance [23]. 

Very recently, [23] proposed a novel method for blind estimation of interleaver parameter when only a limited amount of received data is available. The method in [23] first made additional data by combining the received data. Then it estimated the interleaver parameter by using the average rank deficiency of square matrices composed of the received data and the created additional data. However, in the process of making additional data, a linearity arises which impairs estimation performance. Therefore, improved blind estimation will presumably result from a method that does not produce additional data from scant received data. 

In this paper, we propose an improved method to blindly estimate interleaver parameter without making additional data under the condition of a limited amount of received data. We first generate a matrix by using the received data. We then make square submatrices from the matrix composed of the received data and obtain rank deficiency distribution of the square submatrices. Finally, we estimate the interleaver parameter by comparing rank deficiency distribution of the square submatrices and that of random binary matrices. To validate the proposed method, we show the simulation results in terms of detection probability and the number of false alarms for various limited amounts of received data. 

The rest of the paper is organized as follows. Section II introduces the system model and Section III proposes an improved method for the blind estimation of interleaver parameter from scant data. Section IV shows the simulation results to validate the proposed method, followed by the conclusions in Section V. 

### **II. SYSTEM MODEL** 

Let us assume a transmitter using an ( _nc_ , _kc_ ) linear block code and an interleaver with period _P_ , where _P_ is a multiple of the codeword length _nc_ ; a codeword consists of _kc_ message bits and _nc_ – _kc_ parity bits. The parity bits are generated by the linear combination of message bits and the interleaver changes the order of codeword bits in every period _P_ . We further assume that a total number of the received data bits is _M_ and the predicted interleaving period is _L_ in a non-cooperative context. 

If we sequentially partition the received data as _w_ row vectors of length _L_ , then the _i_ -th row vector **s** _i_ can be written as 



where _w_ = � _<u>ML</u>_ �, ⌊·⌋ is the floor function, _b_<sup>_i_</sup> _j_<sup>isthe</sup><sup>_j_-thbit</sup> of **s** _i_ , _b_<sup>_i_</sup> _j_<sup>∈{0</sup><sup>_,_1}for1≤</sup><sup>_i_≤</sup><sup>_w_and1≤</sup><sup>_j_≤</sup><sup>_L_,and</sup><sup>_w>_</sup> _L_ . If we arbitrarily select _L_ different vectors from the _w_ row vectors and pile up the selected _L_ vectors row by row, we can generate an _L_ × _L_ square matrix **R** . By repeating the process, 

_w_ we can generate a total number of square matrices **R** ’s, _L_ � � _x_ where is the binomial coefficient. � _y_ � 

If the predicted interleaving period _L_ is different from the original interleaving period _P_ , the message bits and the parity bits are not aligned in columns of **R** and the linearity in a codeword is lost [12]; in this case, the rank deficiency of **R** becomes similar to that of a random binary matrix composed of elements in the Galois field GF(2). Therefore, if _L_ is not equal to _P_ , the rank deficiency distribution of matrices **R** ’s will also become similar to that of random binary matrices. The probabilities that the rank deficiency of random binary matrix becomes _ε_ are known to be 0.288788, 0.577576, 0.128350, 0.005239, and 0.000047 when _ε_ equals 0, 1, 2, 3, and 4, respectively [44]. On the other hand, if the predicted interleaving period _L_ is equal to the original interleaving period _P_ , the message bits and the parity bits are aligned in columns of **R** and the linearity in a codeword is maintained [12]. Therefore, if _L_ is equal to _P_ , the rank deficiency distribution of matrices **R** ’s will differ from that of random binary matrices [21], [22]. 

Using the above properties, the methods in [21] and [22] compared the rank deficiency distribution of matrices **R** ’s with that of random binary matrices to estimate interleaving period. These methods generally do estimate the interleaver parameter given sufficient collected data. When the amount of received data is limited such that _w_ is smaller than _P_ , not even a single _P_ × _P_ square matrix **R** can be generated. Therefore, the methods in [21] and [22] become infeasible given a limited amount of data [23]. 

To solve that problem, [23] proposed a novel method for blind estimation of interleaver parameter when only a limited amount of received data is available. The method in [23] makes additional row vectors **c** _J_ ’s by linear combination of _n_ different **s** _i_ ’s, where **c** _J_ = _j_ ⊕∈ _J_<sup>**s**</sup><sup>_j_,</sup><sup>_J_istheindexsetof</sup> size _n_ , and ⊕ denotes modulo-2 addition. For example, when _n_ = 2 and _J_ = { _x, y_ }, **c** _J_ becomes **s** _x_ ⊕ **s** _y_ , where 1 ≤ _x_ ≤ _w_ , 1 ≤ _y_ ≤ _w_ , and _x_ = _y_ . Note that, in this case, _w_ there is a total number of _w_ + vectors, which may be _n_ � � enough vectors to generate square matrices [23]. Meanwhile, in the process of making **c** _J_ ’s, additional linearity among vectors occurs. For example, when _n_ = 2 and _J_ = { _x, y_ }, there is a linear relation among vectors **s** _x_ , **s** _y_ , and **c** _J_ since **c** _J_ = **s** _x_ ⊕ **s** _y_ . Therefore, if we denote the _L_ × _L_ square matrix composed of _L_ different vectors from **c** _J_ ’s and **s** _i_ ’s as **R** N for notational convenience, unlike the rank deficiency of **R** , there are two types of linearity relating to the rank deficiency of **R** N: one is the linearity in a codeword and the other is the linearity among vectors, which additionally occurs in the process of making **c** _J_ ’s [23]. The latter linearity degrades the estimation performance. Therefore, it can be expected that the estimation performance can be improved if there is a blind estimation method without making additional data under the condition of a limited amount 

217283 

VOLUME 8, 2020 

M. Jang _et al._ : Blind Interleaver Parameter Estimation From Scant Data 



of received data. We propose just such an enhanced method in Section III. 

### **III. PROPOSED METHOD** 

When the amount of received data is limited such that _w_ is smaller than _P_ , we cannot obtain rank deficiency distribution because not even a single _P_ × _P_ square matrix can be generated for this case. The method in [23] made additional data to generate a sufficient number of square matrices under the condition of scant data as explained in Section II. The cost of this is degraded estimation, because of the linearity arising from the process of making additional data. To solve this problem, we propose a method by using the rank deficiency distribution of square submatrices obtained from the matrix composed of received data, without making additional data. By comparing the rank deficiency distribution of the square submatrices and that of the random binary matrices, we blindly estimate interleaver parameter without making additional data, even with scant received data. To do this, we first generate a matrix by using the received data. We then make square submatrices from the matrix composed of received data and obtain rank deficiency distribution of the square submatrices. Finally, we estimate the interleaver parameter by comparing rank deficiency distribution of the square submatrices and that of random binary matrices. We develop the proposed method with the following steps. 

If we arrange the _w_ row vectors of (1) row by row, we can generate a _w_ × _L_ matrix **R** a as 



By arbitrarily deleting some rows and columns from the matrix **R** a, we can compose different _k_ × _k_ square submatrices **R** s’s [45], where _k_ is an integer smaller than min( _w_ , _L_ ), 

and min( _x_ , _y_ ) is the min operation. Note that, for a given _k_ , _w L_ we can generate a total number of × different _k k_ � � � � 

square submatrices **R** s’s and this may be a sufficient number of square submatrices to obtain rank deficiency distribution. For example, when we receive 26 × 28 data bits and the predicted interleaving period _L_ is 28, we only have _w_ = <u>2628×28</u> = 26 row vectors. In this case, not even a single 28 × 28 square matrix can be generated. However, if we compose 24 × 24 square submatrices **R** s’s, i.e. _k_ = 24, then 



square submatrices **R** s’s, and this is enough to obtain rank deficiency distribution. 

We examine the rank deficiency distribution of **R** s, which is generated by deleting some rows and columns from **R** a, for two cases: one is for _L_ = _P_ and the other is for _L_ = _P_ . When _L_ = _P_ , the message bits and parity bits are not aligned in 

columns of **R** a in (2). Consequently, if we generate a _k_ × _k_ square submatrix **R** s when _L_ = _P_ , neither the message bits nor parity bits are aligned in columns of **R** s and the linearity in a codeword is lost. In this case, the rank deficiency of **R** s becomes similar to that of a random binary matrix. Therefore, if _L_ = _P_ , the rank deficiency distribution of submatrices **R** s’s will become similar to that of random binary matrices. 

On the other hand, when _L_ = _P_ , the message bits and parity bits are aligned in columns of **R** a in (2). If we compose a _k_ × _k_ square submatrix **R** s when _L_ = _P_ , some of the message bits and parity bits in **R** a are also aligned in columns of **R** s and we expect the linearity in a codeword to be maintained. To show that the linearity in a codeword is maintained in **R** s, we investigate the rank deficiency of **R** s mathematically. If the expected value of rank deficiency of **R** s is larger than that of a random binary matrix, we can consider that the rank deficiency distribution of **R** s is different from that of random binary matrices, and the linearity in a codeword is maintained in **R** s. Therefore, we derive the expected value of minimum rank deficiency of **R** s and show that it is larger than the expected value of rank deficiency of a random binary matrix when _L_ = _P_ . 

We start from a simple case for _P_ = _nc_ and then generalize the result to the case for _P_ = _αnc_ , where _α_ is the number of codewords in an interleaving period. When _P_ = _nc_ , there is only one codeword in an interleaving period. In this case, if we arrange the _w_ row vectors of (1) row by row, we can generate a _w_ × _nc_ matrix **R** a of (2) and the maximum rank of **R** a becomes _kc_ which is the dimension of ( _nc_ , _kc_ ) linear block code. If we make a _k_ × _k_ square submatrix **R** s by deleting some rows and columns from the matrix **R** a, since the rank of **R** s is less than or equal to the rank of **R** a, the maximum rank of **R** s also becomes _kc_ , in other words, the minimum rank deficiency of **R** s becomes _k_ – _kc_ . Therefore, when _L_ = _P_ = _nc_ , the minimum rank deficiency of **R** s, _f_ ( _k_ ), can be obtained by 



where _k_ is the number of rows (or columns) of **R** s. 

Next, we consider the general case for _P_ = _αnc_ , where there are _α_ codewords in an interleaving period. In this case, if we arrange the _w_ row vectors of (1) row by row, we can generate a _w_ × _αnc_ matrix **R** a of (2), and the maximum rank of **R** a becomes _αkc_ , since there are _α_ codewords in each row of **R** a. By deleting some rows and columns from the matrix **R** a, we can obtain a _k_ × _k_ square submatrix **R** s. If we denote _ki_ as the number of columns in **R** s relating to the _i_ -th codeword in each row of **R** a where 1 ≤ _i_ ≤ _α_ and 0 ≤ _ki_ ≤ _nc_ , then � _αi_ =1<sup>_ki_=</sup><sup>_k_andtheminimumrankdeficiencyof</sup><sup>**R**scan</sup> be calculated as<sup>�</sup><sup>_α_</sup> _i_ =1<sup>_f_(</sup><sup>_ki_)from(3).Sincethenumberof</sup> possible _ki_ columns in **R** s relating to the _i_ -th codeword in each row of **R** a for each _ki_ is � _nkci_ � and the number of codewords 

in each row of **R** a is _α_ , there are a total number of � _α nc i_ =1 � _ki_ � 

217284 

VOLUME 8, 2020 





<!-- Start of picture text -->
25<br>|-x-Expected value of minimum rank deficiency of submatrix<br>o Average rank deficiency of submatrix<br>|---Expected value of rank deficiency of random binary matrix| @<br>20<br>eo<br>Lo<br>3 oe<br>S&S i ae<br>oO a<br>a oe<br>mu<br>wq 10 Q-ae? — )<br>iad o-*o.- 3<br>5 ee<br>° 0° 9-*<br>o fe<br>25 30 35 40 45 50<br>Number of Rows (k)<br>20<br>|-x-Expected value of minimum rank deficiency of submatrix<br>o Average rank deficiency of submatrix<br>---Expected value of rank deficiency of random binary matrix|<br>_e<br>15 eo<br>> ae<br>&3) g= o ae ”a<br>S 10 o<br>A a<br>4 a<br>a oe /<br>5 soe<br>° aa° 2 a<br>0.8502b0  tici------------------- +--+ +--+ 2-2-2222 eee ene<br>40 42 44 46 48 50 52 54 56 58 60<br>Number of Rows (k)<br><!-- End of picture text -->

M. Jang _et al._ : Blind Interleaver Parameter Estimation From Scant Data 



**Algorithm 1** Estimation of the Interleaving Period by Using Square Submatrices 

**Notation of Variable** : _Cnt_ denotes the number of matrices generated to calculate rank deficiency distribution. _L_<sup>∗</sup> is the predicted interleaving period. **Input** : _M_ -bit received data 

- 1: **for** _L_<sup>∗</sup> = _L_ min : _L_ max **do** 

- 2: Sequentially partition the received data as _w_ row vectors **s** _i_ ’s with length _L_<sup>∗</sup> 

- 3: Arrange the _w_ row vectors row by row to generate matrix **R** a of (2) 

- 4: **for** _i_ = 1 : _Cnt_ **do** 

- 5: Delete some rows and some columns from the matrix **R** a to obtain _k_ × _k_ square submatrix **R** s 

- 6: Calculate the rank deficiency of **R** s 

- 7: **end** 

- 8: Calculate and record rank deficiency distribution of **R** s’s 

- 9: Calculate _DMSE_ in (5) 

- 10: Update _L_ as _L_<sup>∗</sup> when _DMSE_ is larger than the previous maximum value of _DMSE_ 

- 11: **end** 

- 12: Calculate KLD by using the rank deficiency distribution corresponding to _L_ 

- 13: Declare _L_ as the original interleaving period _P_ when KLD is larger than _γ_ 

- **Output** : Estimated interleaving <u>period</u> _L_ 



**FIGURE 3.** Detection probability according to _k_ when interleaving period is 60 and (15, 11) BCH code is used in an AWGN channel. 

channel are assumed. We limit the amount of received data, _M_ , less than _P_ × _P_ bits in the simulations to validate that the proposed method can effectively estimate the interleaving period when there is only a limited amount of received data available. We examine the detection performance of the proposed method according to _k_ , which is the number of rows (or columns) in a square submatrix **R** s, _γ_ , which is a threshold to control the false alarm, and _M_ , which is the amount of received data. We include the results of the methods in [13] and [23] for comparison. 

Firstly, we investigate the detection performance of the proposed method according to _k_ where _k_ is smaller than 

min( _w_ , _L_ ). Generally, as _k_ increases under the condition of _k_ being less than min( _w_ , _L_ ), the possibility of maintaining linearity in a codeword in **R** s also increases and we can expect better detection performance. We show the detection probability of the proposed method in Fig. 3 by varying _k_ from min( _w_ , _L_ ) – 1 to min( _w_ , _L_ ) – 4, when the interleaving period is 60, (15, 11) BCH code is used, _γ_ is 0.75, and _M_ is 2520 (60×60×0 _._ 7) bits. From Fig. 3, we find that the detection performance improves as _k_ increases, as we expected. Therefore, in general, we can choose _k_ as min( _w_ , _L_ ) – 1 to acquire better estimation performance. For some cases, such as a small values of _w_ and _L_ , if we set _k_ to min( _w_ , _L_ ) – 1, we cannot compose a sufficient number of **R** s’s to obtain a rank deficiency distribution. In such a case, we can choose _k_ smaller than min( _w_ , _L_ ) – 1. Consequently, we set _k_ to a design parameter, and choose _k_ as large as possible to compose a sufficient number of **R** s’s for calculating rank deficiency distribution. 



**FIGURE 4.** Detection probability according to **_γ_** when interleaving period is 60 and (15, 11) BCH code is used in an AWGN channel. 



**FIGURE 5.** Number of false alarms in 10 000 iterations according to **_γ_** when interleaving period is 60 and (15, 11) BCH code is used in an AWGN channel. 

We depict the detection probability and the number of false alarms of the proposed method for various values of _γ_ in Figs. 4 and 5, respectively, when the interleaving period is 60, (15, 11) BCH code is used, _k_ is min( _w_ , _L_ ) – 1, and _M_ is 2520 (60 × 60 × 0 _._ 7) bits. We can see from Fig. 4 that the detection probability increases as _γ_ decreases. And from Fig. 5, we find that the number of false alarms decreases as _γ_ increases. To be 

217286 

VOLUME 8, 2020 

M. Jang _et al._ : Blind Interleaver Parameter Estimation From Scant Data 



specific, when _γ_ is 0, the detection probability becomes better but there are a number of false alarm occurrences. On the other hand, when _γ_ is 1, the detection probability becomes worse but there are only a few false alarms. Therefore, we can confirm from Figs. 4 and 5 that there is trade-off between the detection probability and the number of false alarms according to the design parameter _γ_ . 



**FIGURE 6.** Detection probability according to _M_ when interleaving period is 49 and (7, 4) Hamming code is used in an AWGN channel. 



**FIGURE 7.** Detection probability according to _M_ when interleaving period is 60 and (15, 11) BCH code is used in an AWGN channel. 

Finally, we validate the performance of the proposed method in an AWGN channel according to the amount of received data _M_ in Figs. 6, 7, and 8. We show the detection probabilities when the interleaving period is 49 and (7, 4) Hamming code is used in Fig. 6, and when the interleaving period is 60 and (15, 11) BCH code is used in Fig. 7. We also depict the number of false alarms when the interleaving period is 60 and (15, 11) BCH code is used in Fig. 8. In the simulations, we set _M_ to _P_ × _P_ × _β_ bits for 0 _< β <_ 1, _γ_ to 0.75, and _k_ to min( _w_ , _L_ ) – 1. For comparison, we include the performance of the conventional methods in [13] and [23]. 

From Figs. 6 and 7, we can see that the proposed method is superior to the conventional methods of [13] and [23] in detection probability. When _M_ is _P_ × _P_ × 0 _._ 9 bits, at a detection probability of 0.9, the proposed method achieves signal-to-noise ratio (SNR) gains of about 2.5 dB and 3.4 dB over [13], 1.0 dB and 1.1 dB over [23], in Figs. 6 and 7, 

respectively. For more limited cases of _M_ being 1176 (≈ 49 × 49 × 0 _._ 49) bits in Fig. 6 and 2520 (60×60×0 _._ 7) bits in Fig. 7, the detection probabilities of the proposed method reach 0.9 at SNRs of 6.2 dB and 7.4 dB, respectively, while the conventional methods in [13] and [23] cannot give any meaningful detection results. From Fig. 8, we can see that there are only a few false alarms with the proposed method, where the results are obtained from 10 000 iterations for each _M._ 



**FIGURE 8.** Number of false alarms in 10 000 iterations when interleaving period is 60 and (15, 11) BCH code is used in an AWGN channel. (a) _M_ **=** 3240 (60 **×** 60 **×** 0 **_._** 9) bits. (b) _M_ **=** 2880 (60 **×** 60 **×** 0 **_._** 8) bits. 

From the simulation results, we can see that the proposed method can effectively estimate the interleaving period when there is only a limited amount of received data available. 

### **V. CONCLUSION** 

In this paper, we proposed an improved method for blind estimation of interleaver parameter from scant data. In cases where only a limited amount of received data was available, the previous method estimated interleaver parameter by making additional data with the received data. The cost of this was degraded estimation, because of the linearity arose in the process of making additional data. To solve this problem, we first generated a matrix by using the received data. We then made square submatrices from the matrix composed of the received data and obtained a rank deficiency distribution of the square submatrices. Finally, we estimated the interleaver parameter by comparing rank deficiency distribution of the square submatrices and that of random binary matrices. The proposed method was validated through computer simulations and gave better estimation performance than the conventional methods, given scant received data. Further, for more limited cases of the amount of received data, the proposed method could estimate interleaver parameter whereas the conventional methods in [13] and [23] could not give any meaningful detection 

217287 

VOLUME 8, 2020 

M. Jang _et al._ : Blind Interleaver Parameter Estimation From Scant Data 



results. Therefore, it is expected that the proposed method can effectively estimate interleaver parameter under the condition of scant received data. 

### **ACKNOWLEDGMENT** 

_(Mingyu Jang and Geunbae Kim contributed equally to this work.)_ 

### **REFERENCES** 

- [1] P. Bestagini, S. Milani, M. Tagliasacchi, and S. Tubaro, ‘‘Codec and GOP identification in double compressed videos,’’ _IEEE Trans. Image Process._ , vol. 25, no. 5, pp. 2298–2310, May 2016. 

- [2] X. Jiang, P. He, T. Sun, F. Xie, and S. Wang, ‘‘Detection of double compression with the same coding parameters based on quality degradation mechanism analysis,’’ _IEEE Trans. Inf. Forensics Security_ , vol. 13, no. 1, pp. 170–185, Jan. 2018. 

- [3] X. Liang, Z. Li, Y. Yang, Z. Zhang, and Y. Zhang, ‘‘Detection of double compression for HEVC videos with fake bitrate,’’ _IEEE Access_ , vol. 6, pp. 53243–53253, Sep. 2018. 

- [4] D. Vazquez-Padin, M. Fontani, D. Shullani, F. Perez-Gonzalez, A. Piva, and M. Barni, ‘‘Video integrity verification and GOP size estimation via generalized variation of prediction footprint,’’ _IEEE Trans. Inf. Forensics Security_ , vol. 15, pp. 1815–1830, 2020. 

- [5] B. Kwon, H. Song, and S. Lee, ‘‘Accurate blind Lempel-Ziv-77 parameter estimation via 1-D to 2-D data conversion over convolutional neural network,’’ _IEEE Access_ , vol. 8, pp. 43965–43979, Mar. 2020. 

- [6] P. Yu, H. Peng, and J. Li, ‘‘On blind recognition of channel codes within a candidate set,’’ _IEEE Commun. Lett._ , vol. 20, no. 4, pp. 736–739, Apr. 2016. 

- [7] A. D. Yardi, S. Vijayakumaran, and A. Kumar, ‘‘Blind reconstruction of binary cyclic codes from unsynchronized bitstream,’’ _IEEE Trans. Commun._ , vol. 64, no. 7, pp. 2693–2706, Jul. 2016. 

- [8] A. Bonvard, S. Houcke, R. Gautier, and M. Marazin, ‘‘Classification based on Euclidean distance distribution for blind identification of error correcting codes in noncooperative contexts,’’ _IEEE Trans. Signal Process._ , vol. 66, no. 10, pp. 2572–2583, May 2018. 

- [9] D. Jo, S. Kwon, and D.-J. Shin, ‘‘Blind reconstruction of BCH codes based on consecutive roots of generator polynomials,’’ _IEEE Commun. Lett._ , vol. 22, no. 5, pp. 894–897, May 2018. 

- [10] Z. Wu, Z. Zhong, and L. Zhang, ‘‘Blind recognition of cyclic codes based on average cosine conformity,’’ _IEEE Trans. Signal Process._ , vol. 68, pp. 2328–2339, 2020. 

- [11] R. Swaminathan, A. S. Madhukumar, and G. Wang, ‘‘Blind estimation of code parameters for product codes over noisy channel conditions,’’ _IEEE Trans. Aerosp. Electron. Syst._ , vol. 56, no. 2, pp. 1460–1473, Apr. 2020. 

- [12] G. Burel and R. Gautier, ‘‘Blind estimation of encoder and interleaver characteristics in a non-cooperative context,’’ in _Proc. IASTED_ , Scottsdale, AZ, USA, 2003, pp. 275–280. 

- [13] G. Sicot, S. Houcke, and J. Barbier, ‘‘Blind detection of interleaver parameters,’’ _Signal Process._ , vol. 89, no. 4, pp. 450–462, Apr. 2009. 

- [14] J. Jeong, D. Yoon, J. Lee, and S. Choi, ‘‘Blind reconstruction of a helical scan interleaver,’’ in _Proc. 8th Int. Conf. Inf., Commun. Signal Process._ , Singapore, Dec. 2011, pp. 1–4. 

- [15] R. Swaminathan, A. S. Madhukumar, W. T. Ng, and C. M. S. See, ‘‘Parameter estimation of block and helical scan interleavers in the presence of bit errors,’’ _Digit. Signal Process._ , vol. 60, pp. 20–32, Jan. 2017. 

- [16] S. Ramabadran, A. S. Madhukumar, N. Wee Teck, and C. M. S. See, ‘‘Parameter estimation of convolutional and helical interleavers in a noisy environment,’’ _IEEE Access_ , vol. 5, pp. 6151–6167, Mar. 2017. 

- [17] R. Swaminathan and A. S. Madhukumar, ‘‘Classification of error correcting codes and estimation of interleaver parameters in a noisy transmission environment,’’ _IEEE Trans. Broadcast._ , vol. 63, no. 3, pp. 463–478, Sep. 2017. 

- [18] R. Swaminathan, A. S. Madhukumar, G. Wang, and T. Shang Kee, ‘‘Blind reconstruction of Reed–Solomon encoder and interleavers over noisy environment,’’ _IEEE Trans. Broadcast._ , vol. 64, no. 4, pp. 830–845, Dec. 2018. 

- [19] Y. Xu, Y. Zhong, and Z. Huang, ‘‘An improved blind recognition method of the convolutional interleaver parameters in a noisy channel,’’ _IEEE Access_ , vol. 7, pp. 101775–101784, Jul. 2019. 

- [20] C. Choi and D. Yoon, ‘‘Enhanced blind interleaver parameters estimation algorithm for noisy environment,’’ _IEEE Access_ , vol. 6, pp. 5910–5915, Sep. 2018. 

- [21] C. Choi and D. Yoon, ‘‘Novel blind interleaver parameter estimation in a noncooperative context,’’ _IEEE Trans. Aerosp. Electron. Syst._ , vol. 55, no. 4, pp. 2079–2085, Aug. 2019. 

- [22] G. Kim, M. Jang, and D. Yoon, ‘‘Improved method for interleaving parameter estimation in a non-cooperative context,’’ _IEEE Access_ , vol. 7, pp. 92171–92175, Jul. 2019. 

- [23] M. Jang, G. Kim, Y. Kim, and D. Yoon, ‘‘Blind estimation of interleaver parameter with a limited number of data,’’ _IEEE Access_ , vol. 8, pp. 69160–69166, Apr. 2020. 

- [24] J.-H. Liang, X. Wang, F.-H. Wang, and Z.-T. Huang, ‘‘Blind spreading sequence estimation algorithm for long-code DS-CDMA signals in asynchronous multi-user systems,’’ _IET Signal Process._ , vol. 11, no. 6, pp. 704–710, Aug. 2017. 

- [25] B. Shen and J.-X. Wang, ‘‘Chip rate and pseudo-noise sequence estimation for direct sequence spread spectrum signals,’’ _IET Signal Process._ , vol. 11, no. 6, pp. 727–733, Aug. 2017. 

- [26] H. Mirzadeh Sarcheshmeh, H. Khaleghi Bizaki, and S. Alizadeh, ‘‘PN sequence blind estimation in multiuser DS-CDMA systems with multipath channels based on successive subspace scheme,’’ _Int. J. Commun. Syst._ , vol. 31, no. 12, p. e3591, Aug. 2018. 

- [27] H. WenJia, ‘‘Reconstructing the feedback polynomial of a linear scrambler with the method of hypothesis testing,’’ _IET Commun._ , vol. 9, no. 8, pp. 1044–1047, May 2015. 

- [28] X. Gu, Z. Zhao, and L. Shen, ‘‘Blind estimation of pseudo-random codes in periodic long code direct sequence spread spectrum signals,’’ _IET Commun._ , vol. 10, no. 11, pp. 1273–1281, Jul. 2016. 

- [29] D. Kim, J. Song, and D. Yoon, ‘‘On the estimation of synchronous scramblers in direct sequence spread spectrum systems,’’ _IEEE Access_ , vol. 8, pp. 166450–166459, Sep. 2020. 

- [30] Z. Wu, S. Zhou, Z. Yin, B. Ma, and Z. Yang, ‘‘Robust automatic modulation classification under varying noise conditions,’’ _IEEE Access_ , vol. 5, pp. 19733–19741, Aug. 2017. 

- [31] T. R. Kishore and K. D. Rao, ‘‘Automatic intrapulse modulation classification of advanced LPI radar waveforms,’’ _IEEE Trans. Aerosp. Electron. Syst._ , vol. 53, no. 2, pp. 901–914, Apr. 2017. 

- [32] L. Han, F. Gao, Z. Li, and O. A. Dobre, ‘‘Low complexity automatic modulation classification based on order-statistics,’’ _IEEE Trans. Wireless Commun._ , vol. 16, no. 1, pp. 400–411, Jan. 2017. 

- [33] J. Lee, J. Kim, B. Kim, D. Yoon, and J. Choi, ‘‘Robust automatic modulation classification technique for fading channels via deep neural network,’’ _Entropy_ , vol. 19, no. 9, p. 454, Aug. 2017. 

- [34] D. Zhu, V. J. Mathews, and D. H. Detienne, ‘‘A likelihood-based algorithm for blind identification of QAM and PSK signals,’’ _IEEE Trans. Wireless Commun._ , vol. 17, no. 5, pp. 3417–3430, May 2018. 

- [35] B. Tang, Y. Tu, Z. Zhang, and Y. Lin, ‘‘Digital signal modulation classification with data augmentation using generative adversarial nets in cognitive radio networks,’’ _IEEE Access_ , vol. 6, pp. 15713–15722, Mar. 2018. 

- [36] F. Meng, P. Chen, L. Wu, and X. Wang, ‘‘Automatic modulation classification: A deep learning enabled approach,’’ _IEEE Trans. Veh. Technol._ , vol. 67, no. 11, pp. 10760–10772, Nov. 2018. 

- [37] Y. Wang, M. Liu, J. Yang, and G. Gui, ‘‘Data-driven deep learning for automatic modulation recognition in cognitive radios,’’ _IEEE Trans. Veh. Technol._ , vol. 68, no. 4, pp. 4074–4077, Apr. 2019. 

- [38] S. Zheng, P. Qi, S. Chen, and X. Yang, ‘‘Fusion methods for CNN-based automatic modulation classification,’’ _IEEE Access_ , vol. 7, pp. 66496–66504, May 2019. 

- [39] B. Sklar, _Digital Communications: Fundamentals and Applications_ . Upper Saddle River, NJ, USA: Prentice-Hall, 2001. 

- [40] G. Proakis, _Digital Communications_ , 4th ed. New York, NY, USA: McGraw-Hill, 2001. 

- [41] L. I. Bluestein, ‘‘Interleaving of pseudorandom sequences for synchronization,’’ _IEEE Trans. Aerosp. Electron. Syst._ , vol. AES-4, no. 4, pp. 551–556, Jul. 1968. 

- [42] J. Ramsey, ‘‘Realization of optimum interleavers,’’ _IEEE Trans. Inf. Theory_ , vol. IT-16, no. 3, pp. 338–345, May 1970. 

- [43] R. Garello, G. Montorsi, S. Benedetto, and G. Cancellieri, ‘‘Interleaver properties and their applications to the trellis complexity analysis of turbo codes,’’ _IEEE Trans. Commun._ , vol. 49, no. 5, pp. 793–807, May 2001. 

- [44] V. F. Kolchin, _Random Graphs_ . New York, NY, USA: CUP, 1999. 

- [45] C. Clapham and J. Nicholson, _The Concise Oxford Dictionary of Mathematics_ , 4th ed. Oxford, U.K.: OUP, 2009. 

217288 

VOLUME 8, 2020 

M. Jang _et al._ : Blind Interleaver Parameter Estimation From Scant Data 







MINGYU JANG received the B.S. degree in electronic engineering from Hanyang University, Seoul, South Korea, in 2019, where he is currently pursuing the M.S. degree with the Department of Electronic Engineering. His research interests include digital communication theory and wireless communications. 

GEUNBAE KIM received the B.S., M.S., and Ph.D. degrees in electronic communications engineering from Hanyang University, Seoul, South Korea, in 1991, 1993, and 2012, respectively. He is currently a Research Professor with the Signal Intelligence Research Center, Hanyang University. His research interests include channel coding, signal intelligence, and wireless communications. 



DONGYEONG KIM received the B.S. and Ph.D. degrees in mathematics from Hanyang University, Seoul, South Korea, in 2013 and 2020, respectively, under the supervision of Prof. J. Song. His research interests include cryptanalysis of symmetric-key cryptography, channel coding theory, and post quantum cryptography. 



DONGWEON YOON received the B.S. _(summa cum laude)_ , M.S., and Ph.D. degrees in electronic communications engineering from Hanyang University, Seoul, South Korea, in 1989, 1992, and 1995, respectively. From March 1995 to August 1997, he was an Assistant Professor with the Department of Electronic and Information Engineering, Dongseo University, Busan, South Korea. From September 1997 to February 2004, he was an Associate Professor with the Department of Information and Communications Engineering, Daejeon University, Daejeon, South Korea. Since March 2004, he has been on the faculty of Hanyang University, where he is currently a Professor with the Department of Electronic Engineering and the Director of the Signal Intelligence Research Center. His research interests include digital communications theory and systems, detection and estimation, satellite and space communications, and communication forensics. 

217289 

VOLUME 8, 2020 

