Received March 14, 2020, accepted March 31, 2020, date of publication April 7, 2020, date of current version April 23, 2020.

Digital Object Identifier 10.1109/ACCESS.2020.2986273

## Blind Estimation of Interleaver Parameter With a Limited Number of Data

Department of Electronics and Computer Engineering, Hanyang University, Seoul 04763, South Korea [URL 🔗](https://orcid.org/0000-0001-9631-3500)

Corresponding author: Dongweon Yoon (dwyoon@hanyang.ac.kr)

This work was supported by the Research Fund of Signal Intelligence Research Center supervised by Defense Acquisition Program Administration and Agency for Defense Development of Korea.

ABSTRACT In non-cooperative contexts, one needs to estimate communication parameters by using collected data without any prior information. Particularly, when collecting only a limited number of data, estimation becomes a more challenging task. This paper presents a method for estimation of interleaver parameter when only a limited number of collected data are available. We first create additional data by combining a limited number of collected data. We then investigate the rank deficiency of the matrices composed of the collected and additionally-created data. Finally, we estimate the interleaver parameter by using the difference of average rank deficiencies. Through computer simulations, we validate the proposed method in terms of detection probability and the number of false alarms.

INDEX TERMS Blind detection, non-cooperative context, remote sensing, spectrum surveillance.

modulation [6]–[11], spread spectrum sequence [12], [13], channel coding [14]–[17], interleaving [18]–[27], and source coding [28], [29]. One of the key ideas for estimation in the previous research is using the inherent linearity of the col- lected data relating to linear operations in the communication system. Among the various components of a communication system, the representative components relating to the linear property are channel coding and interleaving, which make data more resilient to the noise, fading, and interference induced in communication channels [30]–[34]. In particular, we focus on estimation of interleaver parameter for a non- cooperative context in this paper.

Interleaver parameter estimation has been studied for many years in many places in the literature [18]–[27]. [18] and [19] used rank of matrix and Gauss-Jordan elimina- tion through pivoting for the estimation, respectively. Refer- ences [20]–[24] estimated the interleaver parameter by eval- uating the number of ones or zeros in each column (or row) of the matrix generated from collected data. Reference [20] proposed a blind reconstruction method of a helical scan interleaver with block channel coded data. For the case of convolutional channel coded data, [21] estimated block and helical scan interleavers, and [22] estimated convolu- tional and helical interleavers. For the cases of block and convolutional channel coded data, [23] addressed block inter- leaver and [24] estimated convolutional interleaver. Further- more, [25]–[27] estimated the interleaver parameter based on

## MINGYU JANG , GEUNBAE KIM , YOONJI KIM , AND DONGWEON YOON , (Senior Member, IEEE) [URL 🔗](https://orcid.org/0000-0001-9631-3500)

## I. INTRODUCTION

Blind estimation of communication parameters can make essential contributions to both cooperative and non- cooperative contexts, such as mobile wireless communica- tions, surveillance systems, and cognitive radios [1]. For cooperative contexts, such as in 4G-LTE and 5G new radio mobile communication systems, some of the communication parameters should be blindly detected among the candidates. For example, user equipment performs blind detection for its corresponding physical downlink control channel in the search space to decode downlink control information which contains the physical layer transmission parameters, e.g., adaptive modulation and coding, power control, and resource information [2]–[5]. Meanwhile, blind estimation of commu- nication parameters has played a more important role in non- cooperative contexts. For non-cooperative contexts, such as spectrum surveillance and cognitive radios, exploiting only the received data, we must blindly estimate the communi- cation parameters used in a transmission system including source coding, channel coding, interleaving, scrambling, modulation and more, because the receiver does not know any parameters used in the transmitter [6]–[29].

Research on the blind estimation ofcommunication param- eters has been conducted, including but not limited to:

The associate editor coordinating the review of this manuscript and approving it for publication was Weipeng Jing . [URL 🔗](https://orcid.org/0000-0001-7933-6946)


the rank deficiency distributions: [25] proposed an estimation algorithm choosing vectors having fewer errors; [26] used binomial distribution to compare rank deficiency distribu- tions for the matrices generated from collected data and from random binary data; and [27] presented an enhanced estima- tion method that can be efficiently applied to more severe channel conditions. The previous methods generally estimate the interleaver parameters under the condition of a sufficient number of collected data. However, if the number of collected data falls below a certain limit, the previous methods become infeasible. In this case, estimation becomes more challenging.

In this paper, we present a method for the estimation of interleaver parameter when only a limited number of collected data are available. We first create additional data by combining a limited number of collected data. We then examine the rank deficiency of the matrices composed of the collected and additionally-created data. Finally, we estimate the interleaver parameter by using the difference of average rank deficiencies. Through computer simulations, we validate the proposed method in terms of detection probability and the number of false alarms.

This paper is organized as follows. Section II introduces the basic idea for the estimation of interleaver parameter. Section III proposes a method for the estimation ofinterleaver parameter when only a limited number of collected data are available. Section IV validates through computer simulations the proposed method in terms of detection probability and the number of false alarms. Section V offers conclusions.

## II. SYSTEM SETUP

Let us assume that transmitter uses an (nc, kc) linear block code and an interleaver with period P which is a multiple of the codeword length nc, where a codeword consists of kc message bits and nc-kc parity bits that are made by linear combinations of the message bits, and the interleaver changes the order of codeword bits in every period P. In a non- cooperative context, the M-bit collected data sequence C can be expressed as

where aq is the q-th bit of the data sequence C and aq ∈ {0, 1} for 1 ≤ q ≤ M. If we sequentially divide the collected data sequence C with a length of predicted interleaving period ˜P and make w row vectors by using the divided data, then the vector multiset SO which consists of w row vectors can be expressed as

where w = M , · is the floor function, and the i-th vector

P˜

si with the length of ˜P is

Let RO be a ˜P × ˜P square matrix generated by arbitrarily selecting ˜P different vectors from w vectors in SO and arrang- ing the selected P˜ different vectors row by row. In this case,

the number of square matrices RO we can generate is wC˜P, where xCy is the binomial coefficient.

If the predicted interleaving period P˜ is different from the original interleaving period P, the linear dependence in a codeword is lost in si, and message and parity bits are not aligned on columns of RO [25]–[27]. In this case, rank deficiency ofRO is similar to that of a matrix generated from random binary data, and consequently, the rank deficiency distribution of RO becomes similar to that of random binary matrices. It is well known that the probabilities that rank deficiencies of a random binary matrix become 0, 1, 2, 3, and 4 are about 0.288788, 0.577576, 0.128350, 0.005239, and 0.000047, respectively [35]. On the other hand, if P˜ is equal to P, the linear dependence in a codeword is maintained in si, and message and parity bits are aligned on columns of RO [25]–[27]. In this case, rank deficiency occurs in RO as the number of parity bits in the interleaving period P, therefore, the rank deficiency distribution ofRO becomes different from that of random binary matrices.

The methods in [25]–[27] use the above properties to estimate interleaving period through comparison between rank deficiency distribution of RO and that of random binary matrices, under the condition of a sufficient number of matri- ces for calculation of rank deficiency distribution. However, if the number of collected data is so limited that not even a single P×P matrix RO can be generated, we cannot calculate the rank deficiency distribution of RO, unlike the methods in [25]–[27]. To solve that problem, we present in this paper a method for estimation of interleaving period by creating additional vectors through combining si’s, and by using the difference of average rank deficiencies.

## III. PROPOSED METHOD

Now we propose a method to estimate the interleaving period under the condition of a limited number of collected data. First, we make the vector multiset SO of (2) from a limited number of collected data. Then, we create additional vectors by linear combinations of n different vectors in SO to obtain a sufficient number of vectors for calculation of the rank deficiency distribution of ˜P × ˜P square matrices, where n ≥ 2. Finally, we estimate the interleaving period by using the difference of average rank deficiencies under the condition of a limited number of collected data. [URL 🔗](#page-0)

When only a limited number of collected data are available in a non-cooperative context, to obtain a sufficient number of vectors for calculation of the rank deficiency distribution, we propose creating additional vectors. Ifwe select n different vectors from the w vectors in SO of (2) generated from a lim- ited number of collected data, and take modulo-2 additions to the selected vectors in every combination, then we have wCn additional vectors that compose the created vector multiset SC [URL 🔗](#page-0)

where I is an index set of I = {1, 2, . . . , w}, |J| is the cardi- nality of J, and ⊕ denotes the modulo-2 addition. By using


two vector multisets, SO of (2) and SC of (4), we can compose a new vector multiset, SN [URL 🔗](#page-0)

Note that the total number of vectors we can acquire becomes w + wCn in (5) and this may be a sufficient number of vectors to generate matrices and calculate rank deficiency distribution. [URL 🔗](#page-0)

Let RN be a ˜P × ˜P square matrix generated by arbitrarily selecting P˜ different vectors from w + wCn vectors in SN of (5) and arranging the selected vectors row by row. For example, if ˜P is 49 and w is 40, we can only obtain 40 vectors from (2). For this case, we cannot generate even a single 49 × 49 square matrix RO, and thus cannot calculate a rank deficiency distribution. On the other hand, if we select two (i.e., n = 2) different vectors from 40 vectors in SO of (2) in every combination, then we can create 40C2 = 780 additional vectors from (4), acquire a total of 820 vectors from (5), and generate 820C49 different 49 × 49 square matrices RN. Note that even when n = 2, we can obtain 820C49 matrices, enough to calculate rank deficiency distribution. [URL 🔗](#page-0)

After creating additional vectors, we have to examine the linear dependence among the vectors in the new vector mul- tiset, SN of (5). To simplify explanation, we take an example when n = 2. In this case, J = {i, j} and cJ becomes [URL 🔗](#page-0)

cJ = c{i,j} = si ⊕ sj in (4). If P˜ is equal to P, since c{i,j} [URL 🔗](#page-0)

in SN of (5) is the modulo-2 addition of si and sj, the linear dependence in a codeword is also maintained in c{i,j} as in si and sj. Therefore, if we generate a ˜P × ˜P square matrix RN by arbitrarily selecting ˜P different vectors in SN, the message and parity bits are aligned on columns of RN as in the matrix RO, and the rank deficiency is the number of parity bits in the interleaving period P. [URL 🔗](#page-0)

On the other hand, if ˜P is different from P, though the linear dependence in a codeword is lost, there is additional linear dependence among vectors in SN, unlike SO. This is due to the following two cases: one is the linear dependence among vectors si, sj, and c{i,j}, because c{i,j} = si⊕sj for i = j, and the

other is the linear dependence among vectors

c{i,j}, c{i,k},

and

c{j,k}, because c{i,j} ⊕c{i,k} = (si ⊕sj)⊕(si ⊕sk) = sj ⊕sk = c{j,k} for i = j = k. Here we have investigated the linear dependence among the vectors in the new vector multiset, SN for the case n = 2, but it can be straightforwardly extended to the general cases for n ≥ 2.

Consequently, if we compose RN by arbitrarily selecting P˜ different vectors in SN, the linearly dependent vectors can be included in RN, so that even if P˜ is different from P, unlike the rank deficiency of RO, the rank deficiency may additionally occur in RN. In other words, unlike the rank deficiency distribution ofRO, even if ˜P is different from P, the rank deficiency distribution of RN is different from that of the random binary matrices. Accordingly, when we estimate the interleaving period using RN, we cannot use conventional methods such as [26] and [27], which compare the rank deficiency distribution of P˜ × ˜P square matrices generated by collected data with that of the random binary matrices.

Therefore, if we use RN for estimation of the interleaving period under the condition of a limited number of collected data, we have to use a new method. We will now examine it in detail.

When ˜P is different from P, as P˜ decreases, the number of the vectors in SN increases, and the number of the linearly dependent vectors that are included in RN, composed of ˜P dif- ferent vectors selected from SN, will tend to decrease. On the other hand, as P˜ increases, the number of the vectors in SN decreases, and the number of the linearly dependent vectors included in RN will tend to increase. Therefore, the rank deficiency of RN will vary with ˜P: there will be a tendency for the rank deficiency of RN to increase, as ˜P increases.

*FIGURE 1. Average rank deficiency versus predicted interleaving period.*

To investigate the tendency of the rank deficiency of RN according to ˜P, we show the rank deficiency ofRN by varying P˜ from 7 to 64 in Fig. 1, where the original interleaving period P is 49, the number of collected data is 2401 (49 × 49) bits, n = 2, and (7, 4) Hamming code is used. For notational convenience, we denote the average rank deficiency ofRN as m( ˜P) and the difference of average rank deficiencies between m( ˜P) and m( ˜P−1) as m( ˜P), i.e., m( ˜P) = m( ˜P)−m( ˜P−1). In Fig. 1, m( ˜P) is obtained by averaging the rank deficiencies of 100 matrices of RN for a given P˜, and we can see that m( ˜P) varies with ˜P. In particular, as P˜ increases, since there is a possibility that the number of linearly dependent vectors included in RN increases, m( ˜P) tends to increase.

Meanwhile, it is also noteworthy that since the rank defi- ciency of RN is determined by the number of parity bits in the interleaving period P due to the linear dependence in a codeword when P˜ is equal to P, m( ˜P) for P˜ = P is larger than the other m( ˜P) for P˜ = P. That is, m( ˜P), the difference of average rank deficiencies between m( ˜P) and m( ˜P− 1), becomes the largest when ˜P is equal to P. This can be a clue for the estimation of the interleaving period. If ˜P is equal to P, the possibility that m( ˜P) becomes the largest is maximized. Therefore, we can decide P˜ as the original interleaving period P when m( ˜P) has the largest value


*FIGURE 2. Difference of average rank deficiencies versus predicted interleaving period.*

To verify this, we depict m( ˜P) in Fig. 2 under the same conditions as in Fig. 1. From Fig. 2, we can see that, when ˜P is 49, m( ˜P) becomes the largest and the estimated interleaving period obtained from (6) is equal to the original interleaving period P.

In a noisy channel, however, m( ˜P) may not reliably be largest even when ˜P is equal to P because the linear depen- dence in a codeword can be lost due to the erroneous bits caused by the noise. In this case, the estimated interleaving period obtained by (6) may not be equal to the original interleaving period P and a false alarm may occur. In this paper, we control the false alarm occurrence by using the gap between the largest and the second largest values of m( ˜P). For this, we set the threshold γ to γ = α + k, where α is the second largest value of m( ˜P) and k is a design parameter. If the largest value of m( ˜P) is greater than γ, that is, if the gap is larger than k, then we declare that the estimated interleaving period obtained by (6) is the original interleaving period. Note that as k increases, the number of false alarms decreases.

In Algorithm 1, we summarize the method for estimation of the interleaving period under the condition of a limited number of collected data, where Pmin and Pmax are minimum and maximum values of ˜P, respectively, and D is the number of matrices RN.

After estimating the interleaving period which is the most important interleaver parameter, other interleaver parame- ters can straightforwardly be estimated by using the pre- vious results, such as the results of [20], [21], and [23]. For example, when the interleaving period is correctly esti- mated, the numbers of rows and columns of helical scan interleaver can be estimated by the methods in [20] and [21], and those of block interleaver can be estimated by the methods in [21] and [23].

## IV. SIMULATION RESULTS

We validate the proposed method in terms of detection prob- ability and the number of false alarms through computer sim- ulations. In the simulations, we assume a random interleaver

Algorithm 1 Estimation of the Interleaving Period by Using the Difference of Average Rank Deficiencies

Input: Collected data sequence C

- 1: for ˜P = Pmin : Pmax do

- 2: Generate vector multiset SO of (2) by sequentially dividing C to the vectors with length ˜P [URL 🔗](#page-0)

- 3: Combine n different vectors in SO by modulo-2 addition and create vector multiset SC of (4) [URL 🔗](#page-0)

- 4: Composing vector multiset SN of (5) [URL 🔗](#page-0)

- 5: for i = 1 : D do

- 6: Construct matrices RN by choosing ˜P vectors from SN and arranging them row by row

- 7: Calculate the rank deficiency of RN

## 8: end

- 9: Average the rank deficiencies of matrices RN to calculate m( ˜P)

## 10: end

- 11: Calculatem( ˜P), where m( ˜P) = m( ˜P) −m( ˜P − 1)

- 12: Decide P in (6) and record the largest value of m( ˜P) and α which is the second largest value of m( ˜P)

- 13: Calculate threshold γ, where γ = α + k

- 14: If the largest value of m( ˜P) > γ, declare P in (6) as the original interleaving period

Output: Estimated interleaving period P

with the interleaving period P, binary phase shift keying modulation, and an additive white Gaussian noise (AWGN) channel. We conduct the simulations when the number of collected data, M, is equal to or less than P × P bits, and include the results of [19] for comparisons. Note that other conventional methods, such as [23] and [25]–[27], cannot estimate the interleaving period even when M is P × P bits because they generally need more than P×P bits of collected data for estimation: method in [23] is based on an L × P rectangular matrix for L > P; and methods in [25]–[27] use the rank deficiency distribution for estimation, which requires a large number of P × P square matrices.

*TABLE 1. Average rank deficiencies and their differences for n.*

Before examining the detection performance of the pro- posed method, we first consider m(P), the value of m( ˜P) when ˜P = P, with regard to n, which is the number of vectors selected from SO for creating additional vectors of SC. For this, we tabulate m(P), m(P), and m (P − 1) for n = 2, 3, 4, and 5 in Table 1, where P is 28, M is 784 (28 × 28) bits, and (7, 4) Hamming code is used when the signal-to-noise


ratio (SNR) is 5 dB. Recall that, for the correct estimation of interleaving period P, the largest value of m( ˜P) must occur when ˜P = P.

From Table 1, we see that as n increases, m (P − 1) decreases and m(P) does not change significantly, and con- sequently, m(P) increases as n increases. The explanation of this follows from Section III: if P˜ = P, e.g., in case of m (P − 1) in Table 1, though the linear dependence in a codeword is lost in the vectors of SN, the rank deficiency may additionally occur due to the linearly dependent vectors included in RN, which is composed of P˜ different vectors selected from SN. Therefore, as n increases, m (P − 1) decreases, since the number ofvectors in SN increases and the possibility that the linearly dependent vectors can be included in RN decreases. On the other hand, if P˜ = P, i.e., in case of m(P) in Table 1, the rank deficiency occurs mainly due to the parity bits aligned on columns of RN because the linear dependence in a codeword is maintained in the vectors of SN. Accordingly, even if n increases, m(P) does not change significantly.

Consequently, as n increases, the possibility that m(P) becomes the largest value increases and we can expect that the detection performance can be improved.

*FIGURE 3. Detection probability for n = 2, 3, 4, and 5 in an AWGN channel.*

Now, we examine the detection performance of the pro- posed method according to n. In Fig. 3, we show the detection probabilities by varying n from 2 to 5, where we use the inter- leaving period 28 with (7, 4) Hamming code, interleaving period 60 with (15, 11) BCH code, and interleaving period 124 with (31, 21) BCH code when M is P×P bits and k is 1. From Fig. 3, we find that the detection performances improve as n increases, as we expected. Performances improve signif- icantly when n varies from 2 to 3, and there are only relatively small improvements when n increases from 3 to more.

In Table 1, we found that as n increases, m (P−1) decreases and m(P) does not change significantly. For a given codeword length, m(P) becomes smaller as the code rate increases because the number of parity bits in the codeword decreases as the code rate increases. Therefore, for a high code rate, to improve detection performance, i.e., to increasem(P), we

should take lager values of n that can significantly decrease m (P − 1). We set n to a design parameter, because the per- formance improvements can be noticeable when n increases from 3 to more for higher code rates.

Under the same simulation conditions, to investigate the detection performance of the proposed method according to k, we depict the detection probabilities and the number of false alarms of the proposed method for k = 0, 0.5, and 1 when n = 3 in Figs. 4 and 5, respectively. From Figs. 4 and 5, we see that the detection probabilities decrease but false alarms also decrease as k increases as we expected in Section III.

*FIGURE 4. Detection probability for k = 0, 0.5, and 1 in an AWGN channel.*

*FIGURE 5. Number of false alarms in 10,000 iterations for k = 0, 0.5, and 1 in an AWGN channel.*

To analyze the detection performance according to M, the number of collected data, which is the main concern of this paper, we show the detection probabilities for inter- leaving period of 28 with (7, 4) Hamming code, interleav- ing period of 60 with (15, 11) BCH code, and interleaving period of 124 with (31, 21) BCH code, in Figs. 6, 7, and 8, respectively. We also depict the number of false alarms in 10,000 iterations for the interleaving period of 124 with (31, 21) BCH code in Fig. 9. In the simulations, we vary M from P×P to P×P×β bits for 0 < β < 1, and set k to 1 and n to 3. For comparisons, the performance for the conventional method of [19] is included.

When M is P × P bits, at a detection probability of 0.9, the proposed method achieves SNR gains of about 2.0 dB,


*FIGURE 9. Number of false alarms in 10,000 iterations for M when interleaving period is 124 and (31, 21) BCH code is used in an AWGN channel.*

*FIGURE 6. Detection probability for M when interleaving period is 28 and (7, 4) Hamming code is used in an AWGN channel.*

the method in [19] cannot give any meaningful detection results. From Fig. 9, we also see that the proposed method has few false alarms even when the number of collected data, M, is small.

From the results, we can expect that the proposed method can effectively estimate interleaver parameter even when only relatively few data are collected.

## V. CONCLUSIONS

In this paper, we presented a novel method for blind esti- mation of interleaver parameter when only a relatively small number of collected data are available. Under the condition of collecting a limited number of data that not even a single P×P square matrix can be generated, the previous estimation methods became infeasible or had degraded estimation per- formances. To solve this problem, we first created additional data by combining the collected data. Then, we investigated the rank deficiency of the matrices composed of the col- lected and additionally-created data. Finally, we estimated the interleaver parameter by using the difference of average rank deficiencies when only a limited number of data are avail- able. We validated the proposed method through computer simulations, showing that the proposed method is applicable under the condition of collecting a limited number of data. Our method for the estimation of interleaver parameter with a limited number of collected data, however, is not restricted to interleaver parameter estimation. The proposed method can be applied to the blind estimation of other communication parameters, such as channel coding parameter, by using the linearity hidden inside the collected data.

(Mingyu Jang and Geunbae Kim contributed equally to this work.)

*FIGURE 7. Detection probability for M when interleaving period is 60 and (15, 11) BCH code is used in an AWGN channel.*

*FIGURE 8. Detection probability for M when interleaving period is 124 and (31, 21) BCH code is used in an AWGN channel.*

1.8 dB, and 1.0 dB over [19] in Figs. 6, 7, and 8, respectively. We see that, with smaller values of M, the proposed method achieves greater SNR gains over [19]: at a detection probabil- ity of 0.9, about 3.1 dB, 2.3 dB, and 1.6 dB over [19] whenM are 666 (≈28×28×0.85) bits in Fig. 6, 3,240 (60×60×0.9) bits in Fig. 7, and 12,301 (≈124 × 124 × 0.8) bits in Fig. 8, respectively. In more severe cases of M, when M are 627 (≈28×28×0.8) bits in Fig. 6, 3,060 (60×60×0.85) bits in Fig 7, and 11,224 (≈ 124 × 124 × 0.73) bits in Fig. 8, the detec- tion probabilities of the proposed method can reach 0.9 at SNRs of 5.7 dB, 7.2 dB, and 8.4 dB respectively, whereas

## ACKNOWLEDGMENT

## REFERENCES

- [1] Z. Zhu and A. K. Nandi, Automatic Modulation Classification: Principles, Algorithms and Applications. Hoboken, NJ, USA: Wiley, 2015.

- [2] S. Ahmadi, 5G NR: Architecture, Technology, Implementation, and Oper- ation of3GPP New Radio Standards. Cambridge, MA, USA: Academic, 2019.

- [3] S. Ye, S. Horng Wong, and C. Worrall, ‘‘Enhanced physical downlink control channel in LTE advanced release 11,’’ IEEE Commun. Mag., vol. 51, no. 2, pp. 82–89, Feb. 2013.


- [4] C. Condo, S. A. Hashemi, A. Ardakani, F. Ercan, andW. J. Gross, ‘‘Design and implementation of a polar codes blind detection scheme,’’ IEEETrans. Circuits Syst. II, Exp. Briefs, vol. 66, no. 6, pp. 943–947, Jun. 2019.

- [5] A. Jalali and Z. Ding, ‘‘Joint detection and decoding of polar coded 5G control channels,’’ IEEE Trans. Wireless Commun., vol. 19, no. 3, pp. 2066–2078, Mar. 2020.

- [6] O. A. Dobre, A. Abdi, Y. Bar-Ness, andW. Su, ‘‘Survey of automatic mod- ulation classification techniques: Classical approaches and new trends,’’ IET Commun., vol. 1, no. 2, pp. 137–156, Apr. 2007.

- [7] W. S. Lin and K. J. R. Liu, ‘‘Modulation forensics for wireless digital com- munications,’’ in Proc. IEEE Int. Conf. Acoust., Speech Signal Process., Las Vegas, NV, USA, Mar. 2008, pp. 1789–1792.

- [8] L. Han, F. Gao, Z. Li, and O. A. Dobre, ‘‘Low complexity automatic modulation classification based on order-statistics,’’ IEEE Trans. Wireless Commun., vol. 16, no. 1, pp. 400–411, Jan. 2017.

- [9] J. Lee, J. Kim, B. Kim, D. Yoon, and J. Choi, ‘‘Robust automatic modula- tion classification technique for fading channels via deep neural network,’’ Entropy, vol. 19, no. 9, p. 454, Aug. 2017.

- [10] D. Zhu, V. J. Mathews, and D. H. Detienne, ‘‘A likelihood-based algorithm for blind identification of QAM and PSK signals,’’ IEEE Trans. Wireless Commun., vol. 17, no. 5, pp. 3417–3430, May 2018.

- [11] F. Meng, P. Chen, L. Wu, and X. Wang, ‘‘Automatic modulation classi- fication: A deep learning enabled approach,’’ IEEE Trans. Veh. Technol., vol. 67, no. 11, pp. 10760–10772, Nov. 2018.

- [12] X.-B. Liu, S. N. Koh, X.-W. Wu, and C.-C. Chui, ‘‘Reconstructing a linear scrambler with improved detection capability and in the presence ofnoise,’’ IEEE Trans. Inf. Forensics Security, vol. 7, no. 1, pp. 208–218, Feb. 2012.

- [13] Y. Ma, L.-M. Zhang, and H.-T. Wang, ‘‘Reconstructing synchronous scrambler with robust detection capability in the presence of noise,’’ IEEE Trans. Inf. Forensics Security, vol. 10, no. 2, pp. 397–408, Feb. 2015.

- [14] T. Xia and H.-C. Wu, ‘‘Novel blind identification of LDPC codes using average LLR of syndrome a posteriori probability,’’ IEEE Trans. Signal Process., vol. 62, no. 3, pp. 632–640, Feb. 2014.

- [15] R. Moosavi and E. G. Larsson, ‘‘Fast blind recognition of channel codes,’’ IEEE Trans. Commun., vol. 62, no. 5, pp. 1393–1405, May 2014.

- [16] A. Refaey, R. Niati, X. Wang, and J. Yves-Chouinard, ‘‘Blind detection approach for LDPC, convolutional, and turbo codes in non-noisy environ- ment,’’ in Proc. IEEE Conf. Commun. Netw. Secur., San Francisco, CA, USA, Oct. 2014, pp. 502–503.

- [17] A. Bonvard, S. Houcke, R. Gautier, and M. Marazin, ‘‘Classification based on Euclidean distance distribution for blind identification of error cor- recting codes in noncooperative contexts,’’ IEEE Trans. Signal Process., vol. 66, no. 10, pp. 2572–2583, May 2018.

- [18] G. Burel and R. Gautier, ‘‘Blind estimation of encoder and interleaver characteristics in a non-cooperative context,’’ in Proc. IASTED, Scottsdale, AZ, USA, 2003, pp. 275–280.

- [19] G. Sicot, S. Houcke, and J. Barbier, ‘‘Blind detection of interleaver param- eters,’’ Signal Process., vol. 89, no. 4, pp. 450–462, Apr. 2009.

- [20] J. Jeong, D. Yoon, J. Lee, and S. Choi, ‘‘Blind reconstruction of a helical scan interleaver,’’ in Proc. 8th Int. Conf. Inf., Commun. Signal Process., Singapore, Dec. 2011, pp. 1–4.

- [21] R. Swaminathan, A. S. Madhukumar, W. T. Ng, and C. M. S. See, ‘‘Param- eter estimation of block and helical scan interleavers in the presence of bit errors,’’ Digit. Signal Process., vol. 60, pp. 20–32, Jan. 2017.

- [22] S. Ramabadran, A. S. Madhukumar, N. Wee Teck, and C. M. S. See, ‘‘Parameter estimation of convolutional and helical interleavers in a noisy environment,’’ IEEE Access, vol. 5, pp. 6151–6167, 2017.

- [23] R. Swaminathan and A. S. Madhukumar, ‘‘Classification of error correct- ing codes and estimation of interleaver parameters in a noisy transmis- sion environment,’’ IEEE Trans. Broadcast., vol. 63, no. 3, pp. 463–478, Sep. 2017.

- [24] Y. Xu, Y. Zhong, and Z. Huang, ‘‘An improved blind recognition method of the convolutional interleaver parameters in a noisy channel,’’ IEEE Access, vol. 7, pp. 101775–101784, 2019.

- [25] C. Choi and D. Yoon, ‘‘Enhanced blind interleaver parameters estimation algorithm for noisy environment,’’ IEEE Access, vol. 6, pp. 5910–5915, 2018.

- [26] C. Choi and D. Yoon, ‘‘Novel blind interleaver parameter estimation in a noncooperative context,’’ IEEE Trans. Aerosp. Electron. Syst., vol. 55, no. 4, pp. 2079–2085, Aug. 2019.

- [27] G. Kim, M. Jang, and D. Yoon, ‘‘Improved method for interleaving parameter estimation in a non-cooperative context,’’ IEEE Access, vol. 7, pp. 92171–92175, 2019.

- [28] M. Tagliasacchi and S. Tubaro, ‘‘Blind estimation of the QP parameter in H.264/AVC decoded video,’’ in Proc. WIAMIS, Desenzano del Garda, Italy, 2010, pp. 1–4.

- [29] P. Bestagini, S. Milani, M. Tagliasacchi, and S. Tubaro, ‘‘Codec and GOP identification in double compressed videos,’’ IEEE Trans. Image Process., vol. 25, no. 5, pp. 2298–2310, May 2016.

- [30] B. Sklar, Digital Communications: Fundamentals and Applications. Upper Saddle River, NJ, USA: Prentice-Hall, 2001.

- [31] G. Proakis, Digital Communications, 4th ed. New York, NY, USA: McGraw-Hill, 2001.

- [32] L. I. Bluestein, ‘‘Interleaving ofpseudorandom sequences for synchroniza- tion,’’ IEEETrans. Aerosp. Electron. Syst., vol. AES-4, no. 4, pp. 551–556, Jul. 1968.

- [33] J. Ramsey, ‘‘Realization of optimum interleavers,’’ IEEE Trans. Inf. The- ory, vol. IT-16, no. 3, pp. 338–345, May 1970.

- [34] R. Garello, G. Montorsi, S. Benedetto, and G. Cancellieri, ‘‘Interleaver properties and their applications to the trellis complexity analysis of turbo codes,’’ IEEE Trans. Commun., vol. 49, no. 5, pp. 793–807, May 2001.

- [35] V. F. Kolchin, Random Graphs. New York, NY, USA: CUP, 1999.

MINGYU JANG received the B.S. degree in electronic engineering from Hanyang University, Seoul, South Korea, in 2019, where he is cur- rently pursuing the M.S. degree with the Depart- ment of Electronics and Computer Engineering. His research interests are in digital communication theory and wireless communications.

GEUNBAE KIM received the B.S., M.S., and Ph.D. degrees in electronic communications engineering from Hanyang University, Seoul, South Korea, in 1991, 1993, and 2012, respec- tively. He is currently a Research Professor at the Signal Intelligence Research Center, Hanyang University. His research interests include channel coding, signal intelligence, and wireless commu- nications.

YOONJI KIM received the B.S. degree in elec- tronic engineering from Hanyang University, Seoul, South Korea, in 2019, where she is cur- rently pursuing the M.S. degree with the Depart- ment of Electronics and Computer Engineering. Her research interests are in digital communication theory and wireless communications.

DONGWEON YOON (Senior Member, IEEE) received the B.S. (summa cum laude), M.S., and Ph.D. degrees in electronic communica- tions engineering from Hanyang University, Seoul, South Korea, in 1989, 1992, and 1995, respec- tively. From March 1995 to August 1997, he was an Assistant Professor with the Department of Electronic and Information Engineering, Dongseo University, Busan, South Korea. From Septem- ber 1997 to February 2004, he was an Associate

Professor with the Department of Information and Communications Engi- neering, Daejeon University, Daejeon, South Korea. Since March 2004, he has been with the Faculty ofHanyang University, Seoul, where he is currently a Professor at the Department of Electronic Engineering and the Director of the Signal Intelligence Research Center. His research interests include digital communications theory and systems, detection and estimation, satellite and space communications, and wireless communications.
