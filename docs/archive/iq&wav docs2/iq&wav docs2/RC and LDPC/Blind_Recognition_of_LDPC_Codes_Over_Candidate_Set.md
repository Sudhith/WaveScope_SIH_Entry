IEEE COMMUNICATIONS LETTERS, VOL. 24, NO. 1, JANUARY 2020 

11 

# Blind Recognition of LDPC Codes Over Candidate Set 

## Zhaojun Wu , Limin Zhang , Zhaogen Zhong , and Renxin Liu 

**_Abstract_ —Adaptive modulation and coding (AMC) techniques have attracted more attention recently because of flexible strategies and dynamic channel quality. Blind recognition of encoder is an important technology for AMC systems because it can improve communication efficiency very well. In this letter, we present a new algorithm to tackle blind low-density paritycheck (LDPC) encoder identification over a given candidate set. Our proposed scheme establishes a cosine conformity (CC) of syndrome, which is a posterior probability that can measure the probability that all parity check relations of the codes are satisfied, and classifies the LDPC encoder leading to maximum average CC over the candidate set. Simulations show that the new method is effective for LDPC encoder identification; the theoretical correct ratio of recognition is consistent with the simulation results, and its performance is improved by nearly 1.5 dB when compared with the existing algorithm.** 

**_Index Terms_ —Adaptive modulation and coding (AMC), blind recognition, low-density parity-check codes (LDPC), cosine conformity (CC).** 

### I. INTRODUCTION 

LIND recognition of channel codes [1]–[3] has increas- **B** ingly attracted the attention of many researchers; it is a very important technique for adaptive modulation and coding (AMC) systems [4], [5]. The AMC transmitter can dynamically select a modulation format and determine a suitable combination of codes over a given candidate set. Therefore, additional bits must be considered in the frame structure data to coordinate or indicate changes in the modulation and coding schemes. This action inevitably sacrifices the spectrum efficiency and channel resources, and blind recognition of channel codes can solve this problem effectively [6], [7]. 

In AMC systems, the receivers already know the predefined encoder candidate set used by the transmitters. The transmitter-receiver pair must classify encoders blindly via the data collected from an arbitrary channel. Existing methods mainly detect a parity-check relationship to identify the encoder parameters. In [8], the detection probability, false alarm probability and missed alarm probability are analyzed for binary symmetric channels (BSCs) and a valuable scheme is proposed that can also be used for blind frame synchronization. In [9], the correctness of the code’s parity-checks is measured by an average log-likelihood ratio (LLR) over white Gaussian noise (AWGN) and is applied to blind recognition of binary LDPC codes, which has remarkable performance. 

Manuscript received October 10, 2019; revised November 4, 2019; accepted November 5, 2019. Date of publication November 13, 2019; date of current version January 8, 2020. This work was supported in part by the National Natural Science Foundation of China under Grant 61179016, and by Taishan Scholar Project of Shandong Province under Grant ts201511020. The associate editor coordinating the review of this letter and approving it for publication was E. Radoi. _(Corresponding author: Limin Zhang.)_ 

The authors are with the Institute of Information Fusion, Chinese University of Aeronautics and Astronautics, Yantai 264001, China (e-mail: iamzlm@163.com). 

Digital Object Identifier 10.1109/LCOMM.2019.2953229 

In [10], the algorithm in [9] is extended to nonbinary LDPC encoders; its practicability is further increased, but because of its complexity, there are many difficulties when performing theoretical analysis of the correct detection probability. In [11], the average LLR is modified to be a cumulative LLR; this idea has been used for blind frame synchronization in [12], [13]. Similarly, the LLR of densities are hard to obtain by theoretical analysis and is only done by simulation. 

In this letter, we are concerned with finding which LDPC encoder, out of a possible set of channel codes, was used to encode data. Although a few algorithms proposing this task have already been introduced in [9]–[11], they all use LLR to measure the correctness of the code’s parity-checks, where the probability density is implicit. In addition, the approximation of LLR is used, which inevitably decreases the recognition performance. We propose to replace the average LLR with average cosine conformity (CC). The new algorithm is totally different from the methods in [9]–[11] and it not only has very low computational complexity, but also has an explicit probability density, which is convenient for theoretical analysis. This letter is organized as follows. The problem statement of blind encoder parameter estimation is described and formulated in section II. The average LLR method is also briefly introduced in section II. Our proposed new approach is presented in detail in section III. Section IV shows our simulation results. Finally, the conclusions are drawn in section V. 

### II. BASIC PROBLEM MODEL AND AVERAGE LLR METHOD 

Consider the general LDPC-coded communication system. At the transmitter, original information bits are grouped in blocks (assuming _N_ groups). The information bits **_b_** _i_ = [ _bi,_ 1 _, bi,_ 2 _, · · · , bi,k_ ] are first encoded to obtain a sequence of coded bits **_c_** _i_ = [ _ci,_ 1 _, ci,_ 2 _, · · · , ci,n_ ], where 1 _≤ i ≤ N, n > k, bi,j, ci,j ∈_ GF(2). Obviously the corresponding code rate is _k/n_ . Normally, LDPC codes are defined by its sparse paritycheck matrix **_H_** , which is a ( _n − k_ ) _× n_ matrix and satisfies **_c_** _i ·_ **_H_**<sup>T</sup> = 0 (the computations are carried out in GF (2). In other words, all the codewords of this code satisfy _n − k_ parity check relations of the form: 



where “ _⊕_ ” denotes the modulo-2 addition, _hj,k_ (1 _≤ k ≤ mj_ ) is the index of the _k_ th nonzero element of the _j_ th row of the parity check matrix **_H_** and _mj_ is the weight of the _j_ th row of **_H_** . 

We denote the candidate set of sparse parity-check matrices by **_H_** Θ = _{_ **_H_** 1 _,_ **_H_** 2 _, · · · ,_ **_H_** _s}_ , where _s_ is the number of codes in set. For an AMC system, the combination of coding schemes in **_H_** Θ is selected dynamically to adapt to a changing channel quality. In this letter, we consider an AWGN channel with noise power _σ_<sup>2</sup> and a binary phase-shift keying (BPSK) 

1558-2558 © 2019 IEEE. Personal use is permitted, but republication/redistribution requires IEEE permission. See http://www.ieee.org/publications_standards/publications/rights/index.html for more information. 

Authorized licensed use limited to: GITAM University. Downloaded on September 13,2026 at 07:08:01 UTC from IEEE Xplore.  Restrictions apply. 

12 

IEEE COMMUNICATIONS LETTERS, VOL. 24, NO. 1, JANUARY 2020 

modulation. The coded bit “0” is mapped to “-1” and “1” is mapped to “1” upon reception of the received vector **_r_** _i_ = [ _ri,_ 1 _, ri,_ 2 _, · · · , ri,n_ ], with _ri,k_ = 2 _ci,k −_ 1 + _wi,k_ (1 _≤ k ≤ n_ ), where _wi,k_ is the zero-mean AWGN with variance _σ_<sup>2</sup> . 

The blind recognition of the LDPC encoders is transformed to find the **_H_**<sup>**ˆ**</sup> in candidate set **_H_** Θ, which maximizes the _AVELR_ , i.e., 



Existing algorithms recognize the **_H_** in the predefined set, which maximizes the average LLR of all codes’ parity-checks. When received soft message sequence is _ri,j_ , the posterior loglikelihood ratio (LLR) is defined by 

Although the statistical distribution of _γi,j_ in formula (10) is analyzed in detail in the appendix of reference [11], no explicit expression is given and most statistical parameters need to be obtained via simulation. In addition, the performance of the algorithm is degraded under low signal-to-noise ratios (SNRs) because an approximation of the LLR is used. 



where 1 _≤ i ≤ N,_ 1 _≤ j ≤ n_ and the posterior probability _P_ ( _ci,j_ = 0 _|ri,j_ ) is provided by the following formula: 

### III. PROPOSED AVERAGE CC METHOD 

In this section, we will present our new blind LDPC recognition method based on the maximum CC of parity-checks. First, we define the CC; then, the probability distribution of CC is studied. Finally, the theoretical ratio of correct recognition is derived for various SNRs. 



Inserting (3) into (2) and yields 



### _A. The Cosine Conformity of Parity-Checks_ 

We are interested in finding _P_ (all parity-checks are satisfied _| r_ ), i.e., 

We apply a cosine transformation to each element on the left side of the equation in Eq. (1). We then multiply them together and denote the result by _Fi,j_ 





where the syndrome checks are independent at a given **_r_** _i_ for long observation sequences and channel codes with a sparse parity-check matrix. 

for 1 _≤ i ≤ N,_ 1 _≤ j ≤ n − k_ . 

Since soft information sequences can only be obtained via matched filter output, we replace _ci,hj,l_ with its posterior probability _P_ � _ci,hj,l_ = 1 _|ri,hj,l_ �. Therefore, we have 

The LLR related to the _i_ th codeword and _j_ th parity-check of the code is given by 



According to Eq. (13), the **_H_** corresponding to the true LDPC encoder will satisfy the Eq. (1) to its greatest extent. The value of (13) is a positive scalar and the closer it is to 1, the higher the reliability of the parameters becomes. Otherwise, when **_H_** is incorrect, the probability of Eq. (1) being established is random for any codewords; so, the sign of _Fi,j_ will only appear randomly. Because the absolute value of the cosine function is less than 1, when _mj_ increases, then _Fi,j_ will decrease, which will deteriorate sharply in low SNR channel environments. A better approach is to select the paritychecking vectors with the minimum weight in **_H_** to calculate the _Fi,j_ . Denoting the minimum weight by _m_ 0 and the set of vectors with the minimum weight to **_h_** = _{_ **_h_** _i|_ 1 _≤ i ≤ n − k, weight_ ( _hi_ ) = _m_ 0 _}_ , we get the definition of average cosine conformity: 

where “⊞” is denoted by the box-plus operation and its is: 



Inserting (6) and (7) to (5), and taking the logarithm of Υ, we arrive at the expression for a cumulative LLR: 



Furthermore, the average LLR formula can be derived as follows: 





Eq. (6), (7), (8) and (9) demonstrate that the calculation of _AVELR_ is rather complex and difficult to analyze theoretically. In [14], _γi,j_ is simplified and the simplified expression is as follows: 

assuming the number of elements in the **_h_** is _K_ and considering its parity-check relations. 

Therefore, the **_H_** in set **_H_ Θ** , which can maximize the value of _AVEF_ is the best estimation encoder, i.e. 





Authorized licensed use limited to: GITAM University. Downloaded on September 13,2026 at 07:08:01 UTC from IEEE Xplore.  Restrictions apply. 



<!-- Start of picture text -->
12 ' op eesseee<br>© my=7.simu, under % nope<br>j[] AOm=Tesima. under% enn a Wks<br>A m=14,simu.m=14.simu. underunder74,%, KMat eT 03 do g £5fey | OmomTsinna. under #4)<br>ot] O ™=19.simu. under # oa P® | 0 m=Tsimu, under %<br>O my =19,simu. under #4 0 ka of p AS |S mo=l4ssimu, under 7%<br>g o. et|——— |[—- Theor. m my=litheor.=7,Theor,’ under- under%under#, | y, pAg a] 22 4| J gb fedg ny Am 5 no mg=10.sima=14,simu,=] Theorundeunderunder7%#4%<br>be Fa o db GO RRARBNA T TM yeHAtheori=liy=19.theor, underunder 247\<br>0 fb ka 03 Ve Ro™\ Vac Maelo une<br>eetioerddabssassosscesossesoend ee adee 4.9 ee i4 ffe 4.5&,8 X\ R Ao<br>ol Pi 46 oa<br>02 teoesh of Py oO find 4.8A AnsAg S8egeea<br>8 ° SNR(dB) > o s ° snes) * 0<br>(a) Means under two hypotheses _—_(b) Variances under two hypotheses<br><!-- End of picture text -->





























14 

IEEE COMMUNICATIONS LETTERS, VOL. 24, NO. 1, JANUARY 2020 



Fig. 2. Performance of the proposed algorithm in simulation and theory. 



Fig. 3. The performance of average CC and LLR method. 

Fig. 2 shows the correct ratio of recognition predicted by Eq. (20) and the simulation results of the proposed scheme. In the simulation, we evaluated the code-rates _R_ =1/2, 2/3 and the block lengths _L_ =1944, 1296 and 648. We find that the prediction achieves high accuracy and the performance of the 1/2 code-rates is better than that of the 2/3 code-rates. The reason for this is that the minimum code weight _m_ 0 of the parity-check matrix with 1/2 code-rates is 7, while _m_ 0 = 11 at 2/3 code-rates. Thus, the discrimination of the distribution at 1/2 code-rates is better than that of the 2/3 code-rates. 

Fig. 3 shows the correct rate of recognition between the proposed CC method and the average LLR algorithm. In Fig. 3, the LDPC encoders in IEEE 802.11n are used, the candidate set consists of three codesword block lengths _L_ =648, 1296 and 1944, and for each block length, four different parity-check matrices _R_ =1/2, 2/3 and 5/6. Hence, the number of sparse parity-check matrices in set is 12. In simulation, the LDPC encoders with a fixed code-rate of 1/2, which block length are 648, 1296 and 1944 respectively are selected as the actual encoders.From the results, we can see that the performance of the new algorithm is improved by nearly 1.5dB compared with the average LLR method for three LDPC encoders using the IEEE 802.11n standard. The reason for this is that the LLR method uses an approximation to simplify the calculation, which results in performance degradation at low SNRs. The cosine transform in the CC method not only reduces the 

computational complexity effectively, but also make full use of soft information; thus, the performance of proposed algorithm will not be reduced. 

### V. CONCLUSION 

In this letter, we proposed a new algorithm to recognize LDPC encoders blindly based on the maximum average cosine conformity of parity-checks. The AVEF probability distribution is derived under two hypotheses and the theoretical correct probability of recognition is obtained by the AVEF distribution, which is verified by a Monte Carlo simulation. Compared with an average LLR method, the performance of the proposed CC scheme is improved by nearly 1.5dB and its computational complexity is reasonable. 

Our new algorithm does not require the transmission of training bits. It relies mainly on the constraint structure within the candidate set. Although the algorithm is aimed at LDPC codes, it is also applicable to recognition of general channel codes. In the future, the focus of research extends the new method to other channel codes, and finally blind decodes channel codes. 

### REFERENCES 

- [1] L. Huang, W. Chen, E. Chen, and H. Chen, “Blind recognition of k/n rate convolutional encoders from noisy observation,” _J. Syst. Eng. Electron._ , vol. 28, no. 2, pp. 235–243, Apr. 2017. 

- [2] Z. Wu, L. Zhang, and Z. Zhong, “A maximum cosinoidal cost function method for parameter estimation of RSC turbo codes,” _IEEE Commn. Lett._ , vol. 23, no. 3, pp. 390–393, Mar. 2019. 

- [3] P. Yu, H. Peng, and J. Li, “On blind recognition of channel codes within a candidate set,” _IEEE Commun. Lett._ , vol. 20, no. 4, pp. 736–739, Apr. 2016. 

- [4] H. C. Wu, M. Saquib, and Z. Yun, “Novel automatic modulation classification using cumulant features for communications via multipath channels,” _IEEE Trans. Wireless Commun._ , vol. 7, no. 8, pp. 3098–3105, Aug. 2008. 

- [5] S.-K. Ahn and K. Yang, “Adaptive modulation and coding schemes based on LDPC codes with irregular modulation,” _IEEE Trans. Commun._ , vol. 58, no. 9, pp. 2465–2470, Sep. 2010. 

- [6] C. Chabot, “Recognition of a code in a noisy environment,” in _Proc. IEEE ISIT_ , Jun. 2007, pp. 2211–2215. 

- [7] R. Swaminathan and A. S. Madhukumar, “Classification of error correcting codes and estimation of interleaver parameters in a noisy transmission environment,” _IEEE Trans. Broadcast._ , vol. 63, no. 3, pp. 463–478, Sep. 2017. 

- [8] R. Moosavi and E. G. Larsson, “A fast scheme for blind identification of channel codes,” in _Proc. IEEE GLOBECOM_ , Dec. 2011, pp. 1–5. 

- [9] T. Xia and H.-C. Wu, “Novel blind identification of LDPC codes using average LLR of syndrome a posteriori probability,” _IEEE Trans. Signal Process._ , vol. 62, no. 3, pp. 632–640, Feb. 2014. 

- [10] T. Xia and H.-C. Wu, “Blind identification of nonbinary LDPC codes using average LLR of syndrome a posteriori probability,” _IEEE Commun. Lett._ , vol. 17, no. 7, pp. 1301–1304, Jul. 2013. 

- [11] R. Moosavi and E. G. Larsson, “Fast blind recognition of channel codes,” _IEEE Trans. Commun._ , vol. 62, no. 5, pp. 1393–1405, May 2014. 

- [12] R. Imad, G. Sicot, and S. Houcke, “Blind frame synchronization for error correcting codes having a sparse parity check matrix,” _IEEE Trans. Commun._ , vol. 57, no. 6, pp. 1574–1577, Jun. 2009. 

- [13] R. Imad and S. Houcke, “Theoretical analysis of a MAP based blind frame synchronizer,” _IEEE Trans. Wireless Commun._ , vol. 8, no. 11, pp. 5472–5476, Nov. 2009. 

- [14] J. Hagenauer, E. Offer, and L. Papke, “Iterative decoding of binary block and convolutional codes,” _IEEE Trans. Inf. Theory_ , vol. 42, no. 2, pp. 429–445, Mar. 1996. 

- [15] _Wireless LAN Medium Access Control (MAC) and Physical Layer (PHY) Specifications Amendment 5: Enhancements for Higher Throughput_ , IEEE Standard 802.11n-2009, 2009. 

Authorized licensed use limited to: GITAM University. Downloaded on September 13,2026 at 07:08:01 UTC from IEEE Xplore.  Restrictions apply. 

