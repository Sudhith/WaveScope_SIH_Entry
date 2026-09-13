**_sensors_** 





## _Article_ 

# **Blind Recognition of Forward Error Correction Codes Based on Recurrent Neural Network** 

## **Fan Mei, Hong Chen and Yingke Lei *** 

School of Electronic Countermeasures, National University of Defense Technology, Hefei 230000, China; meifan14@nudt.edu.cn (F.M.); chenyue@nudt.edu.cn (H.C.) 

***** Correspondence: 22920142204021@stu.xmu.edu.cn; Tel.: +86-133-1960-9706 

### ��������� **�������** 

**Citation:** Mei, F.; Chen, H.; Lei, Y. Blind Recognition of Forward Error Correction Codes Based on Recurrent Neural Network. _Sensors_ **2021** , _21_ , 3884. https://doi.org/10.3390/ s21113884 

**Abstract:** Forward error correction coding is the most common way of channel coding and the key point of error correction coding. Therefore, the recognition of which coding type is an important issue in non-cooperative communication. At present, the recognition of FEC codes is mainly concentrated in the field of semi-blind identification with known types of codes. However, the receiver cannot know the types of channel coding previously in non-cooperative systems such as cognitive radio and remote sensing of communication. Therefore, it is important to recognize the error-correcting encoding type with no prior information. In the paper, we come up with a neoteric method to identify the types of FEC codes based on Recurrent Neural Network (RNN) under the condition of non-cooperative communication. The algorithm classifies the input data into Bose-ChaudhuriHocquenghem (BCH) codes, Low-density Parity-check (LDPC) codes, Turbo codes and convolutional codes. So as to train the RNN model with better performance, the weight initialization method is optimized and the network performance is improved. The experimental result indicates that the average recognition rate of this model is 99% when the signal-to-noise ratio (SNR) ranges from 0 dB to 10 dB, which is in line with the requirements of engineering practice under the condition of non-cooperative communication. Moreover, the comparison of different parameters and models show the effectiveness and practicability of the algorithm proposed. 

**Keywords:** recurrent neural network; forward error correction codes; blind recognition; noncooperative system; parameter initialization 

Academic Editor: Marcin Wo´zniak 

Received: 20 April 2021 Accepted: 1 June 2021 Published: 4 June 2021 

**Publisher’s Note:** MDPI stays neutral with regard to jurisdictional claims in published maps and institutional affiliations. 



**Copyright:** © 2021 by the authors. Licensee MDPI, Basel, Switzerland. This article is an open access article distributed under the terms and conditions of the Creative Commons Attribution (CC BY) license (https:// creativecommons.org/licenses/by/ 4.0/). 

## **1. Introduction** 

FEC coding is the most common way of channel coding and the key point of error correction coding. whose characteristics of mathematics ensure the receivers to correct errors that occurred during the process of transmission, it improves the quality of communication systems and has good real-time performance. The FEC coding types are widely used in non-cooperative communication fields such as adaptive modulation coding (AMC), cognitive radio and remote sensing communication [1]. In the field of information countermeasure, the type of error correction codes of the detected link must be recognized correctly, so as to obtain effective information payload and finally decipher the message of the sender [2]. However, in the context of non-cooperative communication, there is no prior knowledge of the FEC coding types adopted on the detection link, Therefore, it must be identified by the corresponding data analysis methods. In addition, this is the core content of the paper—the blind identification of FEC coding types. Blind recognition of error-correcting code types is also of great significance to improve the accuracy and efficiency of code parameter recognition. 

At present, the recognition of FEC coding types can be divided into two types: full blind recognition and half blind recognition. The full blind recognition is the forward error correction coding type recognition analysis under the condition that the access signal information is completely unknown. However, in some special cases, it is possible to obtain a set of forward error correction coding types that the sender may adopt through 

_Sensors_ **2021** , _21_ , 3884. https://doi.org/10.3390/s21113884 

https://www.mdpi.com/journal/sensors 

2 of 14 

_Sensors_ **2021** , _21_ , 3884 

some prior knowledge. Then, using the intercepted data flow, the forward error correction coding method with the largest matching degree is searched from the alternative set as the estimation of the coding types used in the detection link, which is the basic feature of semi-blind recognition. 

At present, there is extensive research on parameter estimation technologies such as linear block codes [3–5], convolutional codes [6–8], LDPC codes [9,10], BCH codes [11] and Turbo codes [12,13]. However, these algorithms are based on known coding type, solving its generation matrix and generation polynomial to realize parameter identification. Under the condition of non-cooperative communication, the unknown encoding type of receiver will make it hard to the recognition of specific parameters. Therefore, it is crucial to study the recognition of types. At present, the recognition of FEC encoding types is mainly accomplished by mathematical methods according to the large amount of data received. In [14], the author proposed a type recognition algorithm based on rank criterion by using rank characteristics of receiving code words. However, the algorithm only analyzed the rank characteristics of each type separately and didn’t comprehensively analyze and identify them. In [15], a type recognition algorithm for linear block codes and convolutional codes based on run-length features was proposed. This algorithm could recognize linear block codes and convolutional codes well, but it failed to recognize other encoding types. In [16], a coding system identification strategy for error-correcting codes with unknown coding sequences was proposed, which could provide a basic identification process for type recognition. However, it did not study and analyze the coding type identification under the condition of bit error and failed to meet the basic requirements of engineering practice. In [17], the author proposed a general linear block code recognition and analysis method, which had certain engineering practicability and succeeded in improving the recognition efficiency to a certain extent. Despite these considerable advantages, the algorithm lacked a strict mathematical proof. At the same time, this method was also semi-blind and was hard to be used under the condition of full blind recognition. However, the recognition accuracy fell too fast in low SNR environment, failed to meet requirement in practice. Hence, a new identification algorithm with low complexity and high fault-tolerance is needed, which will be applied to many types of forward error correction codes and is convenient for engineering and practical application. 

Deep learning is a subfield of machine learning. Traditional classifiers include linear discriminant analysis (LDA) [18], multi-level perception (MLP) [19] and support vector machine (SVM) [20]. As an emerging method, it has had a transformative impact on the development of natural language processing [21], computer vision [22] and other fields. Deep learning extracts features through multi-layer nonlinear compound operations, which also has a good data expression effect for complex data distribution. In terms of adaptive modulation and coding, it has also achieved satisfactory results [23–26]. The core of deep learning method is hierarchical representation learning, which aims to extract more complex high-level features by combining low-level features, so as to solve the previous tough problems requiring manual design of features [27]. It requires a great number of sample data for training the obtained nonlinear function [28]. The classification accuracy of the function for unknown data is significant. So deep learning can be used to deal with many kinds of signal processing problems. In recent years, deep learning has been draw into the area of recognition of code types. In [29], the authors constructed a deep fusion model based on 1-D convolutional layer and modified 1-D inception architecture to recognize the types of FEC codes and in [30], the authors proposed a convolutional neural network (CNN) model improved by embedding and block mechanism to classify the FEC codes. It achieves higher recognition performance than the algorithms which are based on traditional deep learning. However, these algorithms succeed to recognize the code types in 10 dB or even higher SNR and fail to achieve the goal in low signal to noise ratio. 

In the paper, a code type recognition method based on RNN is raised. The novel method can identify the type of code through the classification process under low signalto-noise ratio conditions. Furthermore, the advantage of this method lies in that any 



<!-- Start of picture text -->
| Transmitter |<br>| Information Coded |<br>| Source Bits k Channel Blocks N BPSK |<br>| Encoder Encoder Modulation |<br>|<br>|<br>/<br>|| FEC Types BPSK Channel:<br>| Recognition Demodulation | n~ N(0,0°)<br>|<br>|<br>| Recevier<br>— eeelCis't<br><!-- End of picture text -->

4 of 14 

_Sensors_ **2021** , _21_ , 3884 

white Gaussian noise channel (AWGN) and the Gaussian noise samples are distributed to _n ∼ N_ (0, _σ_<sup>2</sup> ), _σ ∈ R_ . The SNR is defined as the bit error rate (BER) and bit energy noise ratio (Eb/N0). 

The received codeword is defined as _r_ , which is also called the receiving codeword. Because the symbol vector is disturbed by noise through AWGN channel, then is defined as: 



where _e_ is the error pattern. In general, BPSK demodulation is performed before the types of forward error correction codes are identified. On the basis of the Gaussian distribution of channel noise, the logarithmic likelihood ratio (LLR) of the transmitted information is showed as: 



> _σ_ is the variance of the channel noise and _r_ is the code words of reception and the recognition model of FEC code is used to identify the information bit vector sent by _r_ . In this work, we focus on the recognition of types of FEC codes. 

## **3. The Proposed Approach** 

In the section, we expound in detail the identification method of FEC coding type based on RNN and we will apply and verify the reliability of this method in the next section. 

## _3.1. Data Generation_ 

In the experiment, we use MATLAB to generate data sets of four different coding types. It is assumed that the information in receiving end has been successfully demodulated and perfect frame synchronization has been achieved. Hence, we consider using the BPSK modulation stream at the receiver of the AWGN channel. In the paper, four kinds of FEC codes are used, including LDPC codes and Turbo codes which can be close to the channel capacity. The LDPC codes is a kind of common linear block code, it is characterized by the sparsity of the test matrix of LDPC codes. LDPC code is a block code whose checksum matrix contains only a small number of non-zero elements. It is the sparsity of the check matrix that ensures both the decoding complexity and the minimum code distance increase linearly with the code length. The code itself is indistinguishable from any other block code except that the check matrix is sparse. Turbo codes, also known as cascaded convolutional codes, are based on the combination of recursive system convolutional codes and interleaved techniques. In the paper, the Turbo encoder is set to a fixed size and the initial states of the Recursive System Convolution (RSC) encoder are all zeros. In addition, these two codes, we also recognize BCH code and convolutional code. The BCH codes is a kind of linear block codes, it has strong error-correcting ability, convenient construction, simple coding and decoding and its performance is close to the theoretical value under short and medium code length. Compared with the linear block codes, the convolutional codes are different in that the codes of the current moment are not only related to the information elements of the current moment, but also related to the input information elements of previous moments. The correlation between the code sets makes the convolutional codes have better performance under the condition of the same bit rate and device complexity. 

The work in the article covers the most common codes in the literature, including the following code types: 

Block codes: BCH codes, Turbo codes, LDPC codes. 

Convolutional codes: 1 bit input, 2 bits output and constraint length M = 5 to 8. 

The block codes are usually expressed as the form ( _n_ , _k_ ), where _k_ represents the information bits, _n_ represents the total length of the block codes and _r_ = _n − k_ represents 

5 of 14 

_Sensors_ **2021** , _21_ , 3884 

the length of the monitor bits. Under the condition of _GF_ (2), a group of block codes _C_ can generate a total 2<sup>_k_</sup> of different code words. The expression is: 



In this paper, we use the coding structure and parameters recommended by the consultative committee for space data systems (CCSDS)standard to generate the training and test data sets of LDPC codes and Turbo codes. LDPC codes set consists of three code parameters defined in [31], block length 1024, rate R = 1/2, 2/3, 4/5. The Turbo codes set consists of four parameters defined in block length 1784 and bit rate R = 1/2, 1/3, 1/4 and 1/6. BCH selects four code words, which are B (6,3), B (7,4), B (12,8) and B (15,11). The parity matrix is taken from [32]. 

In this paper, ( _n_ , _k_ , _N_ 0) is used to describe the convolutional code, where _k_ is the number of bits at the input end, _n_ is the number of bits at the output end and _N_ 0 is the length of the coding constraint. Standard rate 1/2 convolutional codes and different constraint lengths are considered as candidate codes, with constraint lengths ranging from 5 to 8. The octal representation of the different code generation polynomials is shown in Table 1. 

**Table 1.** Convolutional codes parameter descriptions. 

|**FEC Codes**|**Code Rates**|**_n_**|**k**|**Generators**|
|---|---|---|---|---|
|Convolutional|1/2|1|2|[23,35]|
|||||[53,75]|
|||||[133,171]|
|||||[237,345]|



## _3.2. Proposed Deep Neural Network Methodology_ 

## 3.2.1. Introduction of Simple RNN 

In recent years, neural network is a hot research object. Further research on artificial neural network promotes the development of deep learning. At present, deep learning has made a series of remarkable achievements in image, text, video, Automatic Speech Recognition (ASR) and other application fields. RNN is a typical network structure in the field of deep learning. Its characteristic is that it can model the temporal changes of sequence data and is suitable for processing it. Because of this characteristic, RNN has been successfully applied in language modeling, speech recognition, sentiment analysis, machine translation and many other aspects and is expected to show a better application prospect in these aspects. Compared with CNN, the innovation of RNN lies in that by introducing the processing of the state of the last time step, the network can make full use of the information of the previous state in the current time and can model the change of sequence data in time, which is suitable for processing the data that changes in time dimension. 

RNN includes input layer, hidden layer and output layer. In addition to fully connection between layers, the nodes of the hidden layer are connected to each other. However, there is no correlation between the nodes of each layer. Through such a design, the state of the hidden layer at the last moment can be added to the calculation of the hidden layer and the output layer at the current time, which is equivalent to using the previous state information to a certain extent. Theoretically, speaking, the current input of the hidden layer can not only be limited to the output of the previous stage of it, but also be related to the hidden layer outputs of the previous several time slices. However, in practice, in order to reduce the complexity of network structure, it is usually assumed that the output of the current hidden layer is only related to the output of the previous stage. 

Simple RNN is a typical structure and Figure 2 shows the basic model of it. 



<!-- Start of picture text -->
que<br>As rain<br>)) @) ED @<br>COI<br><!-- End of picture text -->



<!-- Start of picture text -->
Output<br>Layer<br>Ww, Ww, Ww, W> W><br>Hidden Mig Ve bil eal<br>-<br>Layer<br>Wi W, Wi W, Wi<br>Input<br>Layer<br><!-- End of picture text -->

8 of 14 

_Sensors_ **2021** , _21_ , 3884 

initialized with the Gaussian distribution mentioned above. According to Equation (4), when the residual is calculated and it returned from the hidden layer is received by a time step, the residual of the next time will be multiplied by the weight of the hidden layer. This internal weights of hidden layer neurons are initialized as the matrix _I_ + _A_ which is described above, on the premise of assuming no other residual accumulation, as the hidden layer of residual travels forward by back propagation algorithm and is multiplied by unit matrix _I_ , the next time the hidden layer of residual will remain the same and is multiplied by matrix _A_ which is in line with gaussian distribution. The residual is multiplied by a certain coefficient to control the influence of the previous time step state on this time step. To a certain extent, the improved Simple RNN has the ability to learn long time series correlation, which can have better performance. Compared with the original, the improved Simple RNN has enhanced performance, effectively suppress the gradient disappearance, reduce the computational complexity and improve the training efficiency. 

## **4. Simulation Results** 

In this section, the recognition of the four FEC codes based on the improved RNN network is first simulated. Further considering that the performance of neural network identification is affected by many factors, such as network type, data size, etc., this paper compares different network types, data sizes and the lengths of data, makes comprehensive comparison and summarizes in the end. 

## _4.1. FEC Code Data Test Environment_ 

The experimental setup simulates generating 1 million samples, each of which is 10,000 in length and stored in int32. The SNR of the sample is evenly distributed between _−_ 10 dB and 10 dB. The data set containing 70% of the samples was used as the training channel coding type recognition model and the data set containing 30% of the samples was used as the performance evaluation of the model. All training and testing are done in Keras using Nvidia 1080 Ti GPU. In the training process, we set learning rate as 0.002, if training loss has not reduced after every 10 epochs, set the study rate as 10% of the primary. Training network using batch size as 16 to train 200 epochs. 

## _4.2. Recognition Performance of Code Type_ 

Figure 4 indicates the recognition performance of different FEC codes at _−_ 10 dB to 10 dB. It can be observed from the figure that BCH codes rise fastest, while LDPC codes and Turbo codes rise slowly from _−_ 10 dB to _−_ 5 dB. It is concluded that the more complex the coding is, the higher the SNR is needed to achieve the equivalent classification accuracy. When the SNR is greater than 0 dB, the accuracy of all coding types can reach at least 90%. With the further improvement of SNR, the accuracy of all coding types can reach 99%, all code words can almost be correctly recognized. Furthermore, with the increase of SNR, the recognition accuracy tends to be stable at 99%. 

So as to better show the difference of the accuracy of these coding types at different SNR, we present confusion matrices for several classifiers at specific SNR and compare _−_ the differences of recognition accuracy at low ( 5 dB), medium (0 dB) and high (10 dB). As indicated in the Figure 5, under the circumstance of 10 dB SNR, all code words can be recognized correctly and the classifier has good performance for various code types. 

Similarly, in the Figure 6, when the SNR is 0 dB, errors begin to appear in all kinds of code words, but the overall recognition rate is still very high, above 95%. We can find that the recognition rate of BCH codes is the highest, because BCH code is the most basic code type, its performance is also better. Turbo code is the most misjudgment, which can be understood as a problem caused by close datasets. The confusion matrix under the condition of very low SNR is shown in the Figure 7. It shows that recognition at _−_ 5 dB SNR is challenging. However, it is still possible to recognize each type of codewords in general. The recognition performance of BCH codes is still the best, while the recognition result of Turbo codes is not ideal. Furthermore, we can also find that the convolutional 



<!-- Start of picture text -->
r y T<br>»Toa 5 =a ) )<br>© oe<br>& 09} eo A» |<br>p=}2 Fal Y i» s<br>5 Py (<br>g 08} 4 ‘ :<br>a o Js<br>8g ?rs jMoo<br>&O7F f f<br>nn<br>Zn ¢ a’ -@--BCH<br>v i | - ®- Convolutional<br>9o oO<br>& ost ®—LDPC<br>oO 0.5 °<br>Turbo<br>0.4 A ee ee ee ee ee 2<br>10 8 6 4 2 0 2 4 6 8 10<br>SNR[dB]<br><!-- End of picture text -->



<!-- Start of picture text -->
Confusion Matrix<br>BCH 1.000 0.000 0.000 0.000<br>_. Convolutional 0.000 1.000 0.000 0.000<br>3<br>a}<br>v<br>5<br>LDPC 0.000 0.000 1.000 0.000<br>Turbo 0.000 0.000 0.000 1.000<br>BCH Convolutional LDPC Turbo<br>Predicted Label<br><!-- End of picture text -->



<!-- Start of picture text -->
Confusion Matrix<br>BCH 0.998 0.000 0.000 0.002<br>— Convolutional 0.010 0.988 0.002 0.000<br>5<br>‘<br>fe<br>LDPC 0.010 0.011 0.978 0.001<br>Turbo 0.024 0.018 0.007 0.951<br>BCH Convolutional LDPC Turbo<br>Predicted Label<br><!-- End of picture text -->









<!-- Start of picture text -->
Confusion Matrix<br>BCH 0.877 0.003 0.006 0.114<br>— Convolutional 0.188 0.785 0.015 0.012<br>2<br>‘<br>&<br>LDPC 0.163 0.011 0.808 0.018<br>Turbo 0.186 0.005 0.063 0.746<br>BCH Convolutional LDPC Turbo<br>Predicted Label<br><!-- End of picture text -->



<!-- Start of picture text -->
1p r T T tO 0 8-8-6<br>Py<br>Bos! AoLED H- OHH HH HHOO-4h:<br>3 ay<br>22 os} OLWie ao —2—EE iy= iEEos S<br>AY- a7;ry OO raa 2 i<br>aaa MP | --0--L=8192<br>3 Spo d =- L=4096<br>0: 06+ 6a?*/iw L=2048~*<br>S rw fi --@-- L=1024<br>E T/ Af L=512<br>O° OSEb ipi. —m—[=2=—L=256<br>/y ~-*-~T=128<br>0.4 4 4 se 4 4 4<br>-10 -8 -6 -4 -2 0 2 4 6 8 10<br>SNR[dB]<br><!-- End of picture text -->



<!-- Start of picture text -->
0.95 7<br>£ 0.9 x<br>24<br>5<br>2 0.85 4 y}<br>& 080. rykey<br>g YY,/ ~-@--S=16M<br>3 0.75 Z S=8M<br>% 0.65 | --@--S=1M<br>8 ~#-- $=256K<br>0.55¢ | —@--S=128K<br>on —*e— $=64K<br>“410 8 6 4 2 0 2 4 6 8 10<br>SNR[dB]<br><!-- End of picture text -->







<!-- Start of picture text -->
Ir T T T \ 9-0-6 -6 -s 2 so 6-8-8<br>a —eest=<br>2 0.9} » oe<br>2 ae ge<br>rs 08} 7 Pale —=—MLP<br>& 07} ad Pa xae ~-®--AA typicalsimple RC NN<br>8 Fat 5 ae - @- Improved RNN<br>§ 06; @ x "-- CNN-SVM<br>& 0.55 ae iad<br>O ee<br>8 04+<br>E<br>°<br>?<br>03}<br>ss*<br>0.2<br>10 8 6 4 #2 0 2 4 6 8 10<br>SNR[dB]<br><!-- End of picture text -->

13 of 14 

_Sensors_ **2021** , _21_ , 3884 

of FEC codes. Finally, we compare the performance of the improved RNN in different code lengths and sizes, the results shows when the code lengths _L ≥_ 1024 or sizes _S ≥_ 128 _k_ , the identification accuracy will exceed 90%, which ensures saturation of accuracy and complexity in actual code type recognition. Compared with the identification accuracy and complexity, we finally conclude that improved RNN is in line with the requirements of engineering practice under the condition of non-cooperative communication and has a promising future in recognition of FEC codes. 

**Author Contributions:** Conceptualization, F.M. and Y.L.; methodology, F.M.; software, F.M.; data curation, F.M. and H.C.; writing—original draft preparation, F.M.; visualization, F.M. All authors have read and agreed to the published version of the manuscript. 

**Funding:** This research received no external funding. 

**Institutional Review Board Statement:** Not applicable. 

**Informed Consent Statement:** Not applicable. 

**Data Availability Statement:** Not applicable. 

> **Acknowledgments:** The authors would like to express their thanks to Lu Chen from the National University of Defense Technology for her valuable comments on this paper. 

## **References** 

1. Kuvaja, V. Identification of Error Correction Codes in Signals Intelligence. Master’s Thesis, School of Electrical Engineering, Aalto University, Espoo, Finland, 2015. 

2. Goldsmith, A.; Chua, S. Adaptive coded modulation for fading channels. _IEEE Trans. Commun._ **1998** , _46_ , 595–602. [CrossRef] 

3. Bonvard, A.; Houcke, S.; Gautier, R.; Marazin, M. Classification based on Euclidean distance distribution for blind identification of error correcting codes in non-cooperative contexts. _IEEE Trans. Signal Process._ **2018** , _66_ , 2572–2583. [CrossRef] 

4. Valembois, A. Detection and recognition of a binary linear code. _Discret. Appl. Math._ **2001** , _111_ , 199–218. [CrossRef] 

5. Yardi, A.D.; Vijayakumaran, S.; Kumar, A. Blind reconstruction of binary cyclic codes from unsynchronized bitstream. _IEEE Trans. Commun._ **2016** , _64_ , 2693–2706. [CrossRef] 

6. Ramabadran, S.; Madhukumar, A.S.; Teck, N.W.; See, C.M.S. Parameter estimation of convolutional and helical interleavers in a noisy environment. _IEEE Access_ **2017** , _5_ , 6151–6167. [CrossRef] 

7. Marazin, M.; Gautier, R.; Burel, G. Algebraic method for blind recovery of punctured convolutional encoders from an erroneous bitstream. _IET Signal Process._ **2012** , _6_ , 122–131. [CrossRef] 

8. Wengu, C.; Guoqing, W. Blind recognition of (n _−_ 1)/n rate punctured convolutional encoders in a noisy environment. _J. Commun._ **2015** , _10_ , 260–267. 

9. Xia, T.; Wu, H. Novel blind identification of LDPC codes using average LLR of syndrome a posteriori probability. _IEEE Trans. Signal Process._ **2014** , _62_ , 632–640. [CrossRef] 

10. Cluzeau, M.; Tillich, J. On the code reverse engineering problem. In Proceedings of the 2008 IEEE International Symposium on Information Theory, Toronto, ON, Canada, 6–11 July 2008; pp. 634–638. 

11. Wu, G.; Zhang, B.; Guo, D.; Liang, X. Blind recognition of BCH codes in faster-than-Nyquist signalling system. _Electron. Lett._ **2016** , _52_ , 716–718. [CrossRef] 

12. Côte, M.; Sendrier, N. Reconstruction of a turbo-code interleaver from noisy observation. In Proceedings of the 2010 IEEE International Symposium on Information Theory, Austin, TX, USA, 13–18 June 2010; pp. 2003–2007. 

13. Debessu, Y.G.; Wu, H.; Jiang, H. Novel blind encoder parameter estimation for turbo codes. _IEEE Commun. Lett._ **2012** , _16_ , 1917–1920. [CrossRef] 

14. Barbier, J.; Letessier, J. Forward error correcting codes characterization based on rank properties. In Proceedings of the IEEE International Conference on Wireless Communications & Signal Processing, Nanjing, China, 13–15 November 2009; pp. 1–5. 

15. Li, X.; Zhang, M.; Shi, Y.; Yuan, Q. Blind Identifying of Type of Linear Block Code and Convolutional Code Based on Run Feature. _J. Data Acquis. Proceeding_ **2015** , _30_ , 1205–1214. 

16. Lin, Y. _Research on the Technology of Turbo Coding Recognition in Non-Cooperative Communication_ ; Xidian University: Xi’an, China, 2014. 17. Zhou, J. _Research of Recognition and Analyzation Methods of Channel Codes_ ; National University of Defense Technology: Changsha, China, 2014. 

18. Xie, S.; Imani, M.; Dougherty, E.; Braga-Neto, U. Nonstationary linear discriminant analysis. In Proceedings of the 51st Asilomar Conference on Signals, Systems, and Computers, Pacific Grove, CA, USA, 29 October–1 November 2017. 

19. Wong, M.L.D.; Nandi, A.K. Automatic digital modulation recognition using artificial neural network and genetic algorithm. _Signal Process._ **2004** , _84_ , 351–365. [CrossRef] 

14 of 14 

_Sensors_ **2021** , _21_ , 3884 

20. Wang, D.; Zhang, M.; Cai, Z.; Cui, Y.; Li, Z.; Han, H.; Fu, M.; Luo, B. Combatting nonlinear phase noise in coherent optical systems with an optimized decision processor based on machine learning. _Opt. Commun._ **2016** , _369_ , 199–208. [CrossRef] 

21. He, K.; Zhang, X.; Ren, S.; Sun, J. Deep residual learning for image recognition. In Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition 2016, Las Vegas, NV, USA, 26 June–1 July 2016; pp. 770–778. 

22. Sutskever, I.; Vinyals, O.; Le, Q.V. Sequence to sequence learning with neural networks. _arXiv_ **2014** , arXiv:1409.3215. 

23. O’Shea, T.; Roy, T.; Clancy, T.C. Over-the-Air deep learning based radio signal classification. _IEEE J. Sel. Top. Signal Process._ **2018** , _12_ , 168–179. [CrossRef] 

24. Ali, A.; Yangyu, F.; Liu, S. Automatic modulation classification of digital modulation signals with stacked autoencoders. _Digit. Signal Process._ **2017** , _71_ , 108–116. [CrossRef] 

25. Rajendran, S.; Meert, W.; Giustiniano, D.; Lenders, V.; Pollin, S. Deep learning models for wireless signal classification with distributed low-cost spectrum sensors. _IEEE Trans. Cogn. Commun. Netw._ **2018** , _4_ , 433–445. [CrossRef] 

26. Nachmani, E.; Be’ery, Y.; Burshtein, D. Learning to decode linear codes using deep learning. In Proceedings of the 54th Annual Allerton Conference on Communication, Control, and Computing, Allerton, Monticello, IL, USA, 27–30 September 2016; pp. 341–346. 

27. Goodfellow, I.; Bengio, Y.; Courville, A. _Deep Learning_ ; MIT Press: Cambridge, MA, USA, 2016; pp. 326–366. 

28. LeCun, Y.; Bengio, Y.; Hinton, G. Deep learning. _Nature_ **2015** , _7553_ , 436. [CrossRef] [PubMed] 

29. Wang, J.; Li, J.; Huang, H.; Wang, H. Fine-grained recognition of error correcting codes based on 1-D convolutional neural network. _Digit. Signal Process._ **2020** , _99_ , 102668. [CrossRef] 

30. Li, S.; Zhou, J.; Huang, Z.; Hu, X. Recognition of error correcting codes based on CNN with block mechanism and embedding. _Digit. Signal Process._ **2021** , _111_ , 102986. [CrossRef] 

31. CCSDS. CCSDS Missions [EB/OL]. Available online: http://public.ccsds.org/implementations/missions.aspx (accessed on 24 March 2007). 

32. Xu, X.; Ge, H.; Li, S. An improvement on recurrent neural network by combining convolution neural network and a simple initialization of the weights. In Proceedings of the International Conference of Online Analysis and Computing Science 2016, Chongqing, China, 28–29 May 2016. 

