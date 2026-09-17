

Received April 3, 2019, accepted June 17, 2019, date of publication July 5, 2019, date of current version July 26, 2019. _Digital Object Identifier 10.1109/ACCESS.2019.2927078_ 

# Improved Method for Interleaving Parameter Estimation in a Non-Cooperative Context 

## GEUNBAE KIM, MINGYU JANG, AND DONGWEON YOON , (Senior Member, IEEE) 

Department of Electronics and Computer Engineering, Hanyang University, Seoul 04763, Korea 

Corresponding author: Dongweon Yoon (dwyoon@hanyang.ac.kr) 

This work was supported by the Research Fund of Signal Intelligence Research Center supervised by the Defense Acquisition Program Administration and Agency for Defense Development of Korea. 

- **ABSTRACT** In a non-cooperative context, a sequence acquired from remote sensing through satellites and aircraft can be recognized as an unknown sequence to a receiver who lacks the information of the transmission parameters. Therefore, the transmission parameters have to be estimated to reconstruct the unknown sequence. This paper focuses on the estimation of an interleaving period among transmission parameters and proposes an improved method to blindly estimate the interleaving period. Through computer simulations, we validate the method by analyzing the estimation performance in terms of the detection probability and the false alarm probability in a fading channel. 

**INDEX TERMS** Blind detection, non-cooperative context, remote sensing, spectrum surveillance. 

### **I. INTRODUCTION** 

One of the representative applications of remote sensing through satellites and aircraft including unmanned aerial vehicles (UAV) is spectrum surveillance. A surveillance system gathers intelligence from foreign communication systems in non-cooperative contexts and requires blind estimation of transmission parameters [1], [2]. 

Channel coding and interleaving enable transmitted signals to better withstand the effects of various channel impairments such as noise, interference, and fading, and are essential to establish reliable communications performance [3]–[7]. In non-cooperative contexts such as spectrum surveillance systems, an interleaved sequence acquired from remote sensing can be recognized as an unknown sequence to a receiver who lacks information about the parameter of the interleaver. To reconstruct the unknown interleaved sequence, the parameter of the interleaver has to be estimated. Blind detection involves extensive work to estimate the many transmission parameters, including source coding, channel coding, interleaving, and modulation [8]–[16]. In this paper, we focus only on blind estimation of the interleaving parameter. 

There have been various researches on the estimation of the interleaver parameter throughout the literature [12]–[16]. An algorithm in [12] estimates the interleaving period by using the rank deficiency of the matrices in an 

The associate editor coordinating the review of this manuscript and approving it for publication was Geng-Ming Jiang. 

error-free channel. Interleaving period estimation in [13] uses Gauss-Jordan elimination through pivoting (GJETP) in a binary symmetric channel. In [14], blind estimation of the convolutional and helical interleaver parameters using convolutionally encoded data is presented. Recently, by using the rank deficiency of rectangular matrices composed of the received data having fewer errors, the interleaving period is estimated in [15]. Most recently, an estimation algorithm using a binomial distribution to compare the rank distributions is proposed in [16]. 

Most of these methods have focused on estimating the interleaving period using the linear characteristics of the codeword in the interleaved sequence in noiseless or noisy channels. The interleaving parameter is estimated by using the received data without any error correction because the error correction is carried out after deinterleaving. We therefore expect the estimation performance to be ungracefully degraded by impairments in severe channel conditions. 

In this paper, to improve the estimation performance, we propose an efficient estimation method in three steps: the first is to select the received data having fewer errors, the second is to estimate the interleaving period using a measure, the maximum difference selection (MDS), and the third is to verify the estimated interleaving period while controlling for false alarms using the Kullback-Leibler divergence (KLD). 

Through computer simulations, we validate the proposed method by analyzing the estimation performance in terms of the detection probability and false alarm probability. 

This work is licensed under a Creative Commons Attribution 4.0 License. For more information, see http://creativecommons.org/licenses/by/4.0/ 

92171 

VOLUME 7, 2019 

G. Kim _et al._ : Improved Method for Interleaving Parameter Estimation in a Non-Cooperative Context 



This paper is organized as follows. Section 2 briefly introduces the basic idea for estimation of the interleaving period. Section 3 proposes an improved method for blind estimation of the interleaving period and shows the simulation results, followed by the conclusion in Section 4. 

### **II. BASIC IDEA FOR ESTIMATION** 

Assume an arbitrarily predicted interleaving period _L_<sup>˜</sup> at the receiver side; the original interleaving period _L_ , which is generally a multiple of the length of a codeword; and the number of received data bits _M_ . Further assume that the data is to be block coded before interleaving at the transmitter side. Under these conditions, if we construct the vectors **s** _i_ by grouping the received data by _L_<sup>˜</sup> bits in order, then the received data sequence **r** and the _i_ -th vector **s** _i_ can respectively be written as 



where _m_<sup>_i_</sup> _j_<sup>is the</sup><sup>_j_-th bit of the</sup><sup>_i_-th vector</sup><sup>**s**</sup><sup>_i_,</sup><sup>_mi_</sup> _j_<sup>∈{0</sup><sup>_,_1},</sup><sup>_n_=</sup> _<u>M</u>_ ˜ , in which ⌊ _x_ ⌋ is the largest integer not exceeding _x_ , and � _L_ � _n > L_<sup>˜</sup> . In this case, we can generate an _L_<sup>˜</sup> × _L_<sup>˜</sup> square matrix **R** by placing the randomly selected _L_<sup>˜</sup> different vectors from _n_ vectors in the received data sequence **r** row by row as 



Meanwhile, if we assume an _L_<sup>˜</sup> × _L_<sup>˜</sup> matrix _�_ composed of randomly-generated binary data, as _L_<sup>˜</sup> →∞, the probability _Pε_ that the rank of _�_ becomes _L_<sup>˜</sup> − _ε_ is found to be [17] 





where _ε_ is the rank deficiency. In (4), the probability of becoming full rank ( _ε_ = 0) is 0.288788, and the probabilities of the rank deficiencies being 1, 2, 3, and 4 are 0.577576, 0.128350, 0.005239, and 0.000047 respectively. Note the relatively low probability that _ε_ exceeds 2. By using these results, we can obtain the rank distribution of _�_ . 

When _L_<sup>˜</sup> = _L_ in (3), the messages and parities are not aligned in the same columns, and the rank distribution of **R** , which is obtained by the accumulation of the rank values of each **R** , is similar to that of _�_ . On the other hand, if _L_<sup>˜</sup> = _L_ , the messages and parities are aligned, and the rank distribution of **R** will be different from that of _�_ [15]. Therefore, it is possible to decide whether the interleaving period is correctly estimated or not by comparing the rank distribution of **R** with that of _�_ . 

### **III. PROPOSED ESTIMATION METHOD** 

### _A. PROCESS OF ESTIMATION FOR THE INTERLEAVING PERIOD_ 

The estimation performance is degraded by the impairments in severe channel conditions because the interleaving parameter is estimated by using the uncorrected received data: error correction is carried out after deinterleaving. In this section, to improve the estimation performance, we propose an estimation method in three steps: the first is probabilistically selecting the received data having fewer errors, the second is estimating the interleaving period using the proposed measure, MDS, for detection, and the third is verifying the estimated interleaving period while controlling for false alarm probability using KLD. 

### 1) SELECTION OF THE RECEIVED DATA HAVING FEWER ERRORS 

When the received data sequence includes errors due to severe channel conditions, it is difficult to estimate the interleaving period because the linearity in the codewords is lost. To reduce the influence of errors, one of the best methods is to probabilistically select the vectors **s** _i_ that contain fewer errors from the received data sequence **r** for constructing **R** . 

In this paper, for the selection of **s** _i_ having fewer errors, we adopt the method of [15]. When the rank deficiency of the matrix **R** is larger than 2, the indices of **s** _i_ used in constructing **R** are stored. We can consider these **s** _i_ as having fewer errors because the rank deficiency will be small if there are many errors in **R** . By repeating this process, we construct a set of frequently selected vectors. Then, we construct the _L_<sup>˜</sup> × _L_<sup>˜</sup> matrix **R** again by using the randomly selected _L_<sup>˜</sup> vectors from the frequently-selected set. Next, we again compare the rank distribution of **R** with that of _�_ by using the proposed measure called MDS which will be discussed in the next subsection. 

### 2) MEASURE FOR DETECTION 

In this subsection, we present a measure, MDS, to estimate the interleaving period with the vectors acquired from Section III-A-1. The MDS method checks the similarity of the two discrete probability distributions by using the measure _DMDS_ defined as 



where _P_ ( _X_ = _xi_ ) and _P_ ( _Y_ = _yi_ ) are the probability mass functions (PMF) for the discrete random variables _X_ and _Y_ , respectively. If _P_ ( _X_ = _xi_ ) and _P_ ( _Y_ = _yi_ ) are equal in (5), _DMDS_ becomes zero, and if not, _DMDS_ has a non-zero value. Note that the more the two distributions differ, the larger _DMDS_ becomes. 

We first consider **R** , composed of the received vector having fewer errors, and _�_ , composed of the randomly-generated data. If we denote the rank distribution of **R** as _PR_ ( _X_ = _xi_ ) 

92172 

VOLUME 7, 2019 





<!-- Start of picture text -->
1 9 $ 3 g—— 6 Q S<br>50.8 ri /<br>= bs /<br>3 0.7 a |<br>205°ck0.6 A / // o<br>5 x<br>B04 /<br>°<br>$0.3 /<br>=) 02. -(7,4)Ham,L=28, [13]<br>4 d -©-(7,4)Ham,L=28, [15]<br>0.1 -(7,4)Ham,L=28, [16]<br>09° 6 @ e= __-#oS gs ~©(7,4)Ham,L=28, Proposed<br>4 4.5 5 5.5 6 6.5 7 75 8 8.5 9 9.5 10<br>SNR(dB)<br>(a)<br><!-- End of picture text -->



<!-- Start of picture text -->
(a)<br>0.91 fejas% > >9 ta)g—_3—$— +?<br>50.7 J<br>2 bs<br>3- 0.64 °s<br>205<br>5 J<br>30.4 ;<br>° $ /<br>2 0.3<br>Do | 4-(7,4)Ham,L=35, [13]<br>. / 4 -©-(7,4)Ham,L=35, [15]<br>0.1 / -(7,4)Ham,L=35, [16]<br>0e 0 “g @ya & ~©(7,4)Ham,L=35, Proposed<br>5 5.5 6 6.5 7 75 8 8.5 9 9.5 10<br>SNR(dB)<br>(b)<br><!-- End of picture text -->



<!-- Start of picture text -->
AA<br>A<br>»<br><!-- End of picture text -->



<!-- Start of picture text -->
A<br><!-- End of picture text -->



<!-- Start of picture text -->
A<br><!-- End of picture text -->

A 

A 

A 





<!-- Start of picture text -->
1 % % © i= 6 2)<br>0.9 =<br>2 g bs<br>5 0.7 g “<br>Pr bx<br>° 0.6<br>205i kx<br>= 0.4 t /<br>2 0.3 x /<br>Do“bs és 4 J / £-(15,11)BCH,L=30,-©(15,11)BCH,L=30, [13][15]<br>0.1 / 2 *-(15,11)BCH,L=30, [16]<br>0° y oh. © (15,11)BCH,L=30, Proposed<br>8 8.51S) 9& —S9.5 10 10.5 11 11.5 12 12.5 13<br>SNR(dB)<br>(a)<br><!-- End of picture text -->



<!-- Start of picture text -->
(a)<br>1 2 9 $—$—© : 2)<br>0.9 .<br>¥ m<br>2 0.8 bx<br>Fa} 0.7 ‘ a<br>8 bs<br>S 0.6<br>- & /<br>205 |<br>5 bx<br>204 *<br>° A f<br>203 a |<br>o “A g by<br>Do. f -4-(15,11)BCH,L=45, [13]<br>/ -©-(15,11)BCH,L=45, [15]<br>0.1 VA »(15,11)BCH,L=45, [16]<br>00 4——%of oa o/x -©(15,11)BCH,L=45, Proposed<br>9 9.5 10 10.5 11 11.5 12 12.5 13 13.5 14<br>SNR(dB)<br>(b)<br><!-- End of picture text -->



<!-- Start of picture text -->
200<br>(7,4)Ham,L=28, [13]<br>180 -©-(7,4)Ham,L=28, [15]<br>® 460 *-(7,4)Ham,L=28, [16]<br>E -~©(7,4)Ham,L=28, Proposed<br>8 140<br><x<br>2 120<br>i= 100<br>x)<br>© 80<br>2 60<br>E<br>2 40<br>20<br>6 6.5 7 75 8 8.5 9 9.5 10 10.5 11<br>SNR(dB)<br><!-- End of picture text -->

G. Kim _et al._ : Improved Method for Interleaving Parameter Estimation in a Non-Cooperative Context 



- [12] G. Burel and R. Gautier, ‘‘Blind estimation of encoder and interleaver characteristics in a non-cooperative context,’’ in _Proc. IASTED_ , Scottsdale, AZ, USA, 2003, pp. 275–280. 

- [13] G. Sicot, S. Houcke, and J. Barbier, ‘‘Blind detection of interleaver parameters,’’ _Signal Process._ , vol. 89, no. 4, pp. 450–462, Apr. 2009. 

- [14] S. Ramabadran, A. S. Madhukumar, N. W. Teck, and C. M. S. See, ‘‘Parameter estimation of convolutional and helical interleavers in a noisy environment,’’ _IEEE Access_ , vol. 5, pp. 6151–6167, 2017. 

- [15] C. Choi and D. Yoon, ‘‘Enhanced blind interleaver parameters estimation algorithm for noisy environment,’’ _IEEE Access_ , vol. 6, pp. 5910–5915, Mar. 2018. 

- [16] C. Choi and D. Yoon, ‘‘Novel blind interleaver parameter estimation in a non-cooperative context,’’ _IEEE Trans. Aerosp. Electron. Syst._ , to be published. doi: 10.1109/TAES.2018.2875570. 

- [17] V. F. Kolchin, _Random Graphs_ . New York, NY, USA: Cambridge Univ. Press, 1999. 

- [18] S. Kullback and R. A. Leibler, ‘‘On information and sufficiency,’’ _Ann. Math. Statist._ , vol. 22, no. 1, pp. 79–86, 1951. 



GEUNBAE KIM received the B.S., M.S., and Ph.D. degrees in electronic communications engineering from Hanyang University, Seoul, South Korea, in 1991, 1993, and 2012, respectively, where he is currently a Research Professor with Signal Intelligence Research Center. His research interests include channel coding, signal intelligence, and wireless communications. 



MINGYU JANG received the B.S. degree in electronic engineering from Hanyang University, Seoul, South Korea, in 2019, where he is currently pursuing the M.S. degree with the Department of Electronics and Computer Engineering. His research interests include digital communication theory and wireless communications. 

DONGWEON YOON received the B.S. _(summa cum laude)_ , M.S., and Ph.D. degrees in electronic communications engineering from Hanyang University, Seoul, South Korea, in 1989, 1992, and 1995, respectively. From 1995 to 1997, he was an Assistant Professor with the Department of Electronic and Information Engineering, Dongseo University, Busan, South Korea. From 1997 to 2004, he was an Associate Professor with the Department of Information and Communication Engineering, Daejeon University, Daejeon, South Korea. Since 2004, he has been on the faculty of Hanyang University, where he is currently a Professor with the Department of Electronic Engineering and the Director of the Signal Intelligence Research Center. His research interests include digital communications theory and systems, detection and estimation, satellite and space communications, and wireless communications. 

92175 

VOLUME 7, 2019 

