**_sensors_** 





## _Article_ 

# **Deep Learning-Based Automatic Modulation Classification Using Robust CNN Architecture for Cognitive Radio Networks** 

## **Ola Fekry Abd-Elaziz**<sup>**1,**</sup> ***, Mahmoud Abdalla**<sup>**1,2**</sup> **and Rania A. Elsayed**<sup>**1**</sup> 

- 1 Electronics and Communications Engineering, Zagazig University, Zagazig 44519, Egypt; mabdallah@zu.edu.eg (M.A.); rania_ahmed@zu.edu.eg (R.A.E.) 

- 2 Department of Electronics and Communications Engineering, October 6 University, 6th of October City 12585, Egypt 

- Correspondence: olafekry@zu.edu.eg 

**Abstract:** Automatic modulation classification (AMC) is an essential technique in intelligent receivers of non-cooperative communication systems such as cognitive radio networks and military applications. This article proposes a robust automatic modulation classification model based on a new architecture of a convolutional neural network (CNN). The basic building convolutional blocks of the proposed model include asymmetric kernels organized in parallel combinations to extract more meaningful and powerful features from the raw I/Q sequences of the received signals. These blocks are connected via skip connection to avoid vanishing gradient problems. The experimental results reveal that the proposed model performs well in classifying nine different modulation schemes simulated with different real wireless channel impairments, including AWGN, Rician multipath fading, and clock offset. The performance of the proposed system systems shows that it outperforms its best rivals from the literature in recognizing the modulation type. The proposed CNN architecture remarkably improves classification accuracy at low SNRs, which is appropriate in realistic scenarios. It achieves 86.1% accuracy at _−_ 2 dB SNR. Furthermore, it reaches an accuracy of 96.5% at 0 dB SNR and 99.8% at 10 dB SNR. The proposed architecture has strong feature extraction abilities that can effectively recognize 16QAM and 64QAM signals, the challenging modulation schemes of the same modulation family, with an overall average accuracy of 81.02%. 

**Citation:** Abd-Elaziz, O.F.; Abdalla, M.; Elsayed, R.A. Deep Learning-Based Automatic Modulation Classification Using Robust CNN Architecture for Cognitive Radio Networks. _Sensors_ **2023** , _23_ , 9467. https://doi.org/ 10.3390/s23239467 

Received: 10 October 2023 Revised: 21 November 2023 Accepted: 22 November 2023 Published: 28 November 2023 



**Copyright:** © 2023 by the authors. Licensee MDPI, Basel, Switzerland. This article is an open access article distributed under the terms and conditions of the Creative Commons Attribution (CC BY) license (https:// creativecommons.org/licenses/by/ 4.0/). 

> **Keywords:** automatic modulation classification; raw IQ sequences; deep learning; convolutional neural network; and wireless channel impairments 

## **1. Introduction** 

Automatic modulation classification (AMC) is the core step of non-cooperative wireless communication systems in which receivers have no prior information about received signals. The AMC system plays a fundamental role in many civil and military applications. It is considered the key technique for building an intelligent cognitive radio system for dynamic spectrum access [1]. Conventional AMC approaches are classified into two types: likelihood-based (LB) approaches and feature-based (FB) approaches [2]. LB approaches depend on the likelihood ratio test (LRT), where the modulation classification problem is formulated as a multiple composite hypothesis testing problem based on signal constellation points and parameters, such as signal amplitude, phase, and noise power. The number of hypotheses depends on the number of modulation schemes to classify [3]. The LB modulation classification depends on the calculation of the probability density functions (PDFs) of the received waveform. Maximum likelihood rest [4], average likelihood ratio test (ALRT) [5], generalized likelihood ratio test (GLRT) [4], and hybrid likelihood ratio test (HLRT) [6] are the main methods studied in the literature. Table 1 shows the summary of different LB approaches with comparison criteria probability of correction classification (Pcc). 

_Sensors_ **2023** , _23_ , 9467. https://doi.org/10.3390/s23239467 

https://www.mdpi.com/journal/sensors 

2 of 19 

_Sensors_ **2023** , _23_ , 9467 

**Table 1.** Summary of LB approaches. 

|**Ref.**|**Test**|**Modulation(s)**|**SNR Range**|**PCC % at the Lowest SNR**|**PCC % at the Highest SNR**|
|---|---|---|---|---|---|
|[4]|ML|BPSK, QPSK,8PSK,<br>4QAM,16QAM,64QAM|From 0 to 20 dB|80%|100%|
|[4]|GLRT|BPSK, QPSK,8PSK,<br>4QAM,16QAM,64QAM|From 0 to 20 dB|55%|100%|
|[5]|ALRT|BPSK, QPSK|From_−_7 to 10 dB|80%|100%|
|[6]|HLRT|BPSK, QPSK,8PSK,16QAM|From_−_15 to 15 dB|31%|100%|



These approaches achieve optimal performance if there is prior knowledge of the channel and signal parameters, which is a lake in most applications. However, obtaining these parameters provides higher computation complexity, which is the main drawback of these approaches. The computational complexity of these methods stems from the total number of required operations. In ML (maximum likelihood) detection, without knowing which modulation symbol the signal sample r[n] belongs to, the likelihood is calculated using the average of the likelihood value between the observed signal sample and each modulation symbol Am. The joint likelihood of several observed samples is calculated by the product of all likelihood of individual samples. These values are calculated during the classification process; therefore, the computation complexity should be included as a part of the classifier. In [4], ML modulation detection was used to recognize six different modulation schemes, including BPSK, QPSK, 8PSK, 4QAM, 16QAM, and 64QAM. The total calculations are given by the following: 







where N number of samples being classified among modulations schemes I. Mi denotes the alphabet size of the ith modulation candidate. Conventional FB approaches have two steps: feature extraction and classification. Various handcraft features have been utilized in FB methods. The most extracted features from the received signal are instantaneous features [7], higher order cumulants (HOCs) [8], cyclostationary features [9], and wavelet features [10]. For the classification step, support vector machine (SVM) [11], decision tree (DT) [12], and K- nearest neighbor (KNN) [13] are considered the most used classical classifiers in traditional FB algorithms. The performance of the conventional FB methods is mainly affected by the extracted handcraft features and the applied classifiers; therefore, these methods have limited performance in a complex wireless communication system. Deep learning (DL), a branch of machine learning, has attracted attention due to its powerful automatic feature extraction. Recently, deep learning has been applied for automatic modulation classification (AMC) because it performs well and achieves high classification accuracy, especially at a high signal-noise ratios (SNR) and when many modulation types are used. DL-based AMC automatically handles feature extraction and classification together for extracting more compelling features. Several deep-learning-based AMC architectures are being designed, including convolutional neural networks (CNNs) and recurrent neural networks (RNNs) [14]. The authors of [15] proposed an AMC model using two layers of 128 long short-term memory (LSTM) cells and one dense layer. The authors of [16] proposed a hybrid model which combines LSTM and residual neural network (ResNet). The authors of [17] suggested AMC based on depth LSTM architecture, where the modulated digital signal is fed directly to the system. Traditional convolutional neural network architectures, such as GoogleNet [18] and ResNet [19], are widely applied for image processing which applies 

3 of 19 

_Sensors_ **2023** , _23_ , 9467 

large filter sizes and deep layers. These architectures need modification to be suitable for raw signal data classification. The convolutional neural network has a powerful featurelearning ability, which is considered an efficient method for modulation classification. CNN-based AMC with image representation started in [20]. The authors transformed the received signal into a 227 _×_ 227 binary constellation image using AlexNet to classify four modulation schemes. In [21], they used enhanced gray and three-channel constellation images. Then, the images were fed into two convolutional neural network (CNN)-based DL models, AlexNet and GoogleNet. In [22], the authors proposed network based on the Inception-ResNet network with changing kernel sizes. The authors of [23] proposed an AMC modulation classification based on dense layer dropout CNN (DDrCNN). The modulation schemes are classified by the IQ sequence representation of the received signal. When SNR is 2 dB, the classification accuracy reaches above 97%. In [24], CNN with four pooled convolutional layers and two fully connected layers has been designed for automatic modulation recognition for raw IQ sequences. At an SNR of 18 dB, their model achieved an accuracy of 98.47%. The authors of [25] proposed a SCGNET network for AMC which used two different types of convolutional layers to improve the classification accuracy to 94.4% at 20 dB SNR without increasing network complexity. The authors of [26] designed a bottleneck and asymmetric convolutional model for the classification of different signals. The architecture has ten convolutional layers, three pooling layers, and a fully connected layer. This model achieves an accuracy of 94.97% at 20 dB SNR. In [27], they proposed a convolutional neural network with Stem and Inception modules. The Stem module has four blocks with a convolutional layer, ReLU layer, batch normalization, and a MaxPooling layer. The Inception module is like the Inceptionv3 network [28] with filter size modification. Table 2 contains previous DL-based AMC techniques. 

**Table 2.** Summary of DL-based AMC approaches. 

|**Ref.**|**Technique**|**Dataset**|**Performance Evaluation**|
|---|---|---|---|
|[15]|Modulation Classifcation based on long<br>short-term memory (LSTM)|Modifed RadioML2016.10a dataset|Accuracy of 90% at high SNRs|
|[16]|A hybrid model for AMC based on<br>ResNet and LSTM|RadioML2016.10b dataset|Accuracy of 92% at 18 dB SNR|
|[22]|Modulation classifcation based on<br>Inception network and ResNet|RadioML2016.10b dataset|Accuracy of 93.76% at 14 dB SNR|
|[23]|Dense layer dropout-based CNN<br>architecture for automatic<br>modulation classifcation|Generated dataset with eight<br>modulation schemes|Accuracy of 97% above 2 dB SNR|
|[24]|Modulation classifcation based on<br>convolutional neural network (CNN)|RadioML2016.04c dataset|Accuracy of 98.47% at 18 dB SNR|
|[25]|Three kinds of modules using grouped<br>and separable convolutional layers|RadioML2018.01A dataset|Accuracy of 94.4% at 20 dB SNR|
|[26]|A bottleneck and asymmetric<br>convolutional structure|RadioML2018.01A dataset|Accuracy of 94.97% at 20 dB SNR|
|[27]|CNN model with four stacked<br>convolutional blocks and<br>Inception module|Generated dataset with eleven<br>modulation schemes|Accuracy of 90% at 10 dB SNR|



Although existing DL-based modulation classification methods improve the modulation classification accuracy at high SNR values, some of these models do not achieve an accuracy of more than 95%. In [15], the classification accuracy is limited to 90% at high SNRs. The maximum classification accuracy achieved by model in [16] is 92% at 18 dB SNR. Most recent DL-based AMC models provide a level of confusion regarding QAM16 and QAM64 schemes, the challenging modulation schemes of the same modulation family, as the former is a subset of the later, as in [15,26]. Some of the approaches cause 

4 of 19 

_Sensors_ **2023** , _23_ , 9467 

the classification accuracy to exceed 95% at high SNR values, but this is at the expense of increasing the computational complexity in terms of number of trainable parameters and the inference time, as in [23,24,27]. It can be seen from the worldwide literature that the recognition rate of radio modulation based on DL achieves a low recognition rate of SNR below 0 dB, which decreases with the decrease in SNR. Generally, the recognition rate for SNR above 10 dB is higher (about 90%). However, the recognition rate of SNR below 0 dB is very low (generally less than 50%). Therefore, further research is needed in order to improve the recognition rate of SNR below 0 dB. 

## _1.1. Problem Statement_ 

In non-cooperative communication systems, automatic modulation recognition is an essential technique in intelligent receivers to recognize various modulation types. Deep learning-based modulation classification achieved significant improvements and promising results for monitoring and controlling the radio spectrum. 

Recently, DL-based AMC approaches are designed to improve the accuracy at high SNR values, which is not convenient in realistic scenarios. At low SNR values, the signals have various impairments, including AWGN, multipath fading, and Clock Offset, which make modulation classification at low SNRs a challenging target. 

## _1.2. Our Contribution_ 

This paper proposes a novel CNN architecture for robust automatic modulation classification for raw IQ sequences of the received signals under various SNR values. The main contributions of our proposed model are summarized as follows: 

- Design a novel convolutional neural network architecture based on a proposed convolutional block with a skip connection that remarkably improves classification accuracy at low SNR below 0 dB compared with state-of-the-art models. Thus, the proposed model is convenient in realistic scenarios. 

- The proposed architecture has strong feature extraction abilities, which improves the discrimination of 16QAM and 64QAM which are challenging modulation schemes in DL-based AMC models. 

The remainder of the paper is structured as follows: Section 2 describes the signal model and the dataset generation used in this work. The proposed model is presented in Section 3. Performance analysis of the proposed system and a comparison of existing systems are presented in Section 4. Section 5 concludes the paper and presents future work avenues. 

## **2. Signal Model and Dataset Generation** 

## _2.1. Signal Model_ 

The received modulated signal _S_ ( _t_ ) can be formulated using Equation (4): 



where _Aq_ and _Ai_ are the quadratures and in-phase components (I/Q) of the signal, respectively; ∆ _f_ is the carrier frequency offset due to oscillator imperfections; ∆ _θ_ is the phase offset caused by the distance between transmitter and receiver; and _εT_ is time due to sampling rate offset, where _T_ is the symbol period. Due to channel impairments, signals are affected by several noises among them, of which additive white Gaussian noise (AWGN) and Rician fading are the most common noises. According to these noises, the received wireless signal can be expressed using Equation (5): 



where _n_ ( _t_ ) is AWGN; n is the number of paths due to the Rician fading channel; _ak_ ( _t_ ) is the of gain the k-th path; and _τk_ ( _t_ ) is the gain of the _k_ -th delay. Figure 1 shows the 

TX RX U c c 0 c Vv Source a signal Source Channel Signal 2 Modulation Signal Channel Source Recovered Encoder Encoder Modulator 5 classifier Demodulator Decoder Decoder signal 



<!-- Start of picture text -->
BPSK<br>2 > QPSK ai 8PSK<br>a | act 4 11a! — |<br>-2 -2 -2<br>Oo 500 1000 o 500 1000 oO 500 1000<br>- GFSK . CPFSK PAM4<br>3 41 s 1 | "| l ( 3 41 f<br>} | |<br>5. =, <4 | 1 |<br>=2 -2 -2<br>o 500 1000 o 500 1000 o 500 1000<br>16QAM 64QAM B-FM<br>- 2 1 Wu<br>=o Raitt \" AY = of [I A fy | =m o<br>x° = “4<br>o soo 1000 o 500 1000 o 500 1000<br><!-- End of picture text -->



<!-- Start of picture text -->
WHHHHE<br><!-- End of picture text -->

- WHHHHE Ete ai 

8 of 19 

_Sensors_ **2023** , _23_ , 9467 

shortcut connection prevents degradation problems in deep networks such that when _F_ ( _x_ ) tends to zero, our model still has non-zero weights and continues to learn. Mathematically, this can be expressed as Equation (9): 



It also prevents the vanishing gradient problem while updating the weights in backpropagation, resulting in improving the overall accuracy of the proposed model. In the shortcut path, a convolutional layer associated with the batch normalization layer is put to match the input/output dimensions of block 3. The structure of block 3 is shown in Figure 4c, which includes three parallel branches. Each branch has a convolutional layer of 32 kernels with a stride of (1, 2) followed by a batch normalization layer. In the proposed network, three convolutional layers with asymmetric kernels of sizes 1 _×_ 1, 1 _×_ 3, and 3 _×_ 1 are used to extract more meaningful and powerful features. To increase the convergence of the proposed network, these layers are organized in parallel. The feature maps from the three branches are concatenated at the end of each block. Table 4 shows the detailed description and configuration of the proposed network which includes the output size of each layer and the filter size for each convolutional layer. The block diagram of the proposed automatic modulation classification system is shown in Figure 5. 

**Table 4.** Proposed network layout. 

|**Layer**|**Output Size**|**Remarks**|
|---|---|---|
|Input|2_×_1024_×_1||
|Conv Block 1|2_×_512_×_32|32_×_(1_×_8), stride (1,1)<br>Max-pooling (1,2), stride (1,2)|
|Block2|2_×_256_×_96|32_×_(1_×_1), 32_×_(1_×_3), 32_×_(3_×_1)<br>96_×_(1_×_1), stride (1,2)<br>Feature map concatenation|
|Addition<br>Block 2|2_×_256_×_96<br>2_×_128_×_96|Addition layer<br>32_×_(1_×_1), 32_×_(1_×_3), 32_×_(3_×_1)<br>96_×_(1_×_1), stride (1,2)<br>Feature map concatenation|
|Addition<br>Block 2|2_×_128_×_96<br>2_×_64_×_96|Addition layer<br>32_×_(1_×_1), 32_×_(1_×_3), 32_×_(3_×_1)<br>96_×_(1_×_1), stride (1,2)<br>Feature map concatenation|
|Addition<br>Block 2|2_×_64_×_96<br>2_×_32_×_96|Addition layer<br>32_×_(1_×_1), 32_×_(1_×_3), 32_×_(3_×_1)<br>96_×_(1_×_1), stride (1,2)<br>Feature map concatenation|
|Pool|1_×_1_×_96|Average pooling (2,32)|
|FC|1_×_1_×_9|Fully connected layer|
|Softmax|9||





<!-- Start of picture text -->
a |<br>Features extraction and classification<br>'!<br>1i<br>aa Training 5 1 oO:BFS Trained Network<br>Dataset fi !<br>IQ sequences !!eelte<br>Typeof<br>Test Set Trained NetWOk Gd modulation<br>scheme<br><!-- End of picture text -->



<!-- Start of picture text -->
100 ——<br>a oe<br>90<br>80 ——_*— Proposed model<br>—*=— Kim et al. (2020)<br>rey @— Mumtaz et al. (2021)<br>gs 70<br>|<br>o<br>°<br><= 60<br>=<br>2<br>S 50<br>=<br>3<br>s 40<br>oO<br>30<br>20<br>10<br>-20 -15 -10 -5 oO 5 10 15 20<br>SNR [dB]<br><!-- End of picture text -->



<!-- Start of picture text -->
35<br>= 30<br>”<br>= 25<br>®<br>=<br>2 20<br>°<br>—<br>a<br>£15<br>><br>o<br>© 10<br>ra)<br>°<br><5<br>0<br>-20 -15 -10 -5 0 5 10 15<br>SNR(dB)<br><!-- End of picture text -->

GS accuracy improvement of the propoed model over Kim et al. (2020) MEE accuracy improvement of the propoed model over Mumtaz et al. (2021) 



<!-- Start of picture text -->
soon FREI | 07% 01% aan oz | [osx /a7%|<br>g conncesk 05%02% (07%BM BEM06% 07%05% 04%07% |o1%)01%02%03% 0%)05%<br>SForopsorw| o sxo 00%aa 00%04% 0%BRM EMoan) tee| con1407 % | 0 03 %)<br>orsK 12% | 05% | 16% 10% 05% ERM on% ar 09% |<br>crspaw oemzmam |io%)ar)asx11 orm02%) oroz06%01%)02m)ow)RMP[as ormARMM 07%)oomMY<br>"=" BH om eH ce ga on™ cost<br>Predicted Class<br><!-- End of picture text -->



<!-- Start of picture text -->
soon HBMaRA| oom [aon [vox] oz |iaay<br>stonorsk| |inanlBBBom | 04% NR67% 01%07% a442%) 09H04% —_s078/| 20% [9%47%<br>©g arsxoru oan20% || 36%) 17») 19%74% 02%KEMP 22% sae10% 07% 19% 11%39%<br>corsk| zm | 25% 47% 09% ome EMD oe 2% a7<br>orspanors [isassn7m |  13x)ron7am)21%/ 15%torn oamisa01maz n  ox osecox|RRR(30%ioz  MA1%00%<br>go oF ot oe ooo onthe<br>Predicted Class<br><!-- End of picture text -->



<!-- Start of picture text -->
voor BB 0%] 2%] 05%] a5%]os%|  [raralroen<br>coon 30% BM oem 04% som) | 8H 82%<br>g Grok 50% 09H 00% 55% 05% | Ta% 70%<br>© ern |oon 17% oom BREN 12% 00% 03% | 17% | 20%<br>F cProKepsx 2637 % 6279 % 4275 % |  04%10% BOOM16%  0%[EE | 11726 % | 8 06 %<br>crsK osm 10% 05%) 02%) EBM 7% 1%<br>Paw ss 107m 50% 02% om) | 71<br>QPSK 54% 76% 6% 04% 55% 02% 01% BSH<br>gar we oH ge pe oH ontt™ oe<br>Predicted Class<br><!-- End of picture text -->



<!-- Start of picture text -->
oS<br> CoE<br>erse:ozw or BEMCeCeozn | loaw)<br>ed<br>Benes asi one oz, | Baan! osm<br>=<<br>eC<br>eo" ge oo ge & ow oe2<br>Predicted Class<br><!-- End of picture text -->



<!-- Start of picture text -->
ee):<br>cen<br>©:SS<br>a<br>genom) om©: om |g<br>Forrsk| om || RM fess [orm<br>a<br>2 :<br>a:<br>=», ge eo et om on oe<br>Predicted Class<br><!-- End of picture text -->



<!-- Start of picture text -->
sommes<br>saan [ome [ [soe [oan [ [res [een<br>wesc ore | 13BE FARMvx [oan [o nsan [ons [omy| [an |  125a |<br>Sd«°C<br>Serax! ons [oon ze [ore ARM ozs [ons | 15<br>Ce<br>°°: MI<br>a<br>passat [au [oom won | 07 | 09m RRB oon<br>OPSK 94 | uam tan] | oss | omy | omy | ome BRM<br>eo" st om oF get col ow et<br>Predicted Class<br><!-- End of picture text -->



<!-- Start of picture text -->
3<br>2 Pas sine, Pies ee = wi ic<br>2 aSei SakohSEE ote ne og tePE RBBins So Spiesee as<br>4 | AeBE ere Keka ae a a<br>ae ogee pea Sg SEPA SF<br>age EDGR AS tae SSeeS<br>-1  ERS SESS. Sarto a we Bie een Ie Messe %<br>orb SA Nears Ree oe eeOe<br>2]| ane Pra ede, os : Sate i See ec<br>2 ComiteQh oie oes? area<br>.3 e BEM |. C e aA e SeeSSeS Set aS AS WeAertsSess 3 pee:a<br>e BPSK [*."S-: SAAS SRST eS ae<br>e cprsk|  ~*oSS gee See:<br>-4 e@@ GFSKPAM4 Sutoee. aeen a”eee oo<br>© _aPsk<br>-5<br>4 -2 o 2 4<br><!-- End of picture text -->



<!-- Start of picture text -->
60<br>© 16QAM Site<br>© 64QAM .<br>40 ®  8PSK ox. Saytseeae<br>e B-FM . “pee<br>© BPSK<br>@ CPFSK<br>@ GFSK . hie.<br>20 @ PAM4<br>sos © . ee = feeae -<br>gfpeeRR Pet tle ees:ES ote<br>° dem... eaeReat ek:es ; ;<br>Seg. SRS eer<br>-20 ? *S oapute Repeateen gheefag<br>< Stew<br>-40<br>-60 -40 -20 ft) 20 40 60<br><!-- End of picture text -->



<!-- Start of picture text -->
60 ;<br>Se . yy ayee = oS<br>9) ARSRRHS ye | ER. aS eR T A ter Sy<br>Be —_ fastx<br>20; eee we aie<br>0 Wa eee ABs SseJ<br>PS Fis 7 Stee<br>_ gts. xi<br>-20 anger Fd an : e@ 16QAM<br>soeae Sees © s40AM<br>-40 e a nt,e *S85a27 ° BFM<br>Rea Nafta - © BPSK<br>% 4s ©  CPFSK<br>-60 : : = @@ GFSKPAM4<br>e aPsk<br>-80<br>-60 -40 -20 oO 20 40 60 80<br><!-- End of picture text -->



<!-- Start of picture text -->
60<br>= eo oe.<br>e= nese.B-FM epeesibsReet<br>40 BPSK x<br>© CPFSK<br>@ GFSK<br>20 @e@ aPskPAM4 ;PxPSSri, 2 5etheae; P<br>priS alere. "RRS ooagers e - ae.Biss<br>7 RSPE ee. i<br>Shree Sor<br>-20 . % a3= "=ageet 7 ae ee<br>. : PIS<br>-40<br>-40 -20 oO 20 40 |<br><!-- End of picture text -->



<!-- Start of picture text -->
100 a> = 3<br>90 4{7}4 — += — 6416 QAM<br>jt °—B-FM<br>— 80 ! 8psk<br>ss 4 fe —*— Bpsk<br>> 70 t/-* --¥--- CPFSK<br>S ZK 1 ! + GFSK<br>3 60 a ea «- PAM4<br>c°504=-~ = Y4 4’<br>=§ fo4<br>= 40 ft¥<br>— eo! 77<br>2 30 fe<br>& rye<br>oO 7<br>20 ow a<br>47<br>10 oe “a<br>e e ca<br>a ae<br>oL==<br>-20 -15 -10 -5 (0) 5 10 15 20<br>SNR (dB)<br><!-- End of picture text -->



<!-- Start of picture text -->
100 ——<—=——<br>90<br><= 80<br>oSs 70<br>=<br>3<br>=z 60<br>c<br>a=<br>ct 50<br>o<br>=<br>an<br>8 40<br>oO<br>= 30<br>o<br>— 20<br>——*—— Proposed model<br>10 ——=— Kim et al. (2020)<br>e— Mumtaz et al. (2021)<br>oO<br>-20 -15 -10 -5 Oo 5 10 15 20<br>SNR [dB]<br>(a)<br>100 ——— —<br>90<br>— 80<br>sf<br>rey<br>& 70<br>_—<br>Ss<br>oO<br>=z 60<br>ij<br>2<br>ct 50<br>o<br>=<br>n<br>8 40<br>Oo<br>= 30 —_—_. 7. oe _<br>3<br>3S 20<br>—*— Proposed model<br>40 ——*=— Kim et al. (2020)<br>e— Mumtaz et al. (2021)<br>oO<br>-20 -15 -10 -5 oO 5 10 15 20<br>SNR [dB]<br>(b)<br><!-- End of picture text -->



<!-- Start of picture text -->
100 ——S—}—_s<br>(a———~_——=—SSLR= 0.02,128SS — batch—— —size<br>90 # — LR= 0.01,256 batch size<br>{/ ——®—@— LR= 0.0 21 , 256128 batch size<br>Oo<br>gs> 80 ff<br>><br>=z8 70 {/<br>275 /y<br>2 60<br>@D<br>ES<br>© 50 y Y<br>40 EfoG<br>ne ~_<br>30<br>-20 -15 -10 5 (0) 5 10 15 20<br>SNR [dB]<br>100 tat :<br>Pe —©— (3 blocks of block2)<br>90 yiYi ———4— (4(5 blocksblocks ofof block2)block2)<br>Ci >— (6 blocks of block2)<br>Foy 80 mMjDp<br>gs ey<br>=3 70 g/<br>LM<br>om<br>=So5 60 osJ,VyD<br>‘B®s&s 50 LsZo,D<br>Oo Zz<br>40 a<br>_4 aE<br>30¢—@—_~<br>20<br>-20 -15 -10 -5 oO 5 10 15 20<br>SNR [dB]<br><!-- End of picture text -->



<!-- Start of picture text -->
100 ee<br>_<br>—=— with 3 tap filter<br>90 «— with 5 tap filter<br>© — with 7 tap filter<br>><br>o& 80<br>5<br>8 4<br>I<br>2<br>=< 70 /<br>S 60<br>=<br>n<br>g /<br>oO 50 Wa<br>40 LOWa J<br>— — —— “a<br>30<br>-20 -15 -10 -5 f] 5 10 15 20<br>SNR [dB]<br>100 ———<br>go / °— with 16 filters<br>ie «— with 24 filters<br>>— with 64 filters<br>rcy 80 —=— with 32filters<br>£570 4<br>o<br>¢<br>S=oO 60<br>E:==7 50 Lf Af<br>© «40 A<br>30<br>20<br>-20 -15 -10 -5 oO 5 10 15 20<br>SNR [dB]<br><!-- End of picture text -->

18 of 19 

_Sensors_ **2023** , _23_ , 9467 

## **5. Conclusions and Future Work** 

This paper proposes a robust model based on a new architecture of CNN for the automatic modulation classification of nine modulation schemes in the presence of different wireless channel impairments, including AWGN, Rician multipath fading, and clock offset. The results revealed that the classification accuracy of the proposed model compared with the other two methods is the highest, along with varying SNR values from _−_ 20 dB to 18 dB. The proposed method improves the classification accuracy at low SNRs where the accuracies are 60.9% and 86.1% at _−_ 6 dB and _−_ 2 dB, respectively; hence, the proposed model is appropriate in realistic scenarios. In addition to high levels of SNRs, the accuracy could be near 100%. The proposed architecture has strong feature extraction abilities that can effectively recognize 16QAM and 64QAM signals, the challenging modulation schemes of the same modulation family, with an overall average accuracy of 81.02%. Summing up these results confirms the proposed automatic modulation classification model’s excellent robustness, which makes it an effective method in non-cooperative wireless communication systems and many applications such as electronic military warfare. In future work, we plan to design a faster model while maintaining the same accuracy at high SNRs and improving the classification accuracy at very low SNRs. 

**Author Contributions:** Conceptualization, O.F.A.-E., R.A.E. and M.A.; Methodology, O.F.A.-E., M.A. and R.A.E.; Software, O.F.A.-E.; Validation, O.F.A.-E. and R.A.E.; Formal analysis, O.F.A.-E.; Investigation, O.F.A.-E. and R.A.E.; Resources, O.F.A.-E. and R.A.E.; Data curation, O.F.A.-E.; Writing—original draft, O.F.A.-E.; Writing—review & editing, O.F.A.-E., R.A.E. and M.A.; Visualization, O.F.A.-E., M.A. and R.A.E.; Supervision, M.A. and R.A.E. All authors have read and agreed to the published version of the manuscript. 

**Funding:** This research received no external funding. 

**Institutional Review Board Statement:** Not applicable. 

**Informed Consent Statement:** Not applicable. 

**Data Availability Statement:** The research data can be available via email requirement. 

## **References** 

1. Wang, F.; Shang, T.; Hu, C.; Liu, Q. Automatic Modulation Classification Using Hybrid Data Augmentation and Lightweight Neural Network. _Sensors_ **2023** , _23_ , 4187. [CrossRef] [PubMed] 

2. Snoap, J.A.; Popescu, D.C.; Latshaw, J.A.; Spooner, C.M. Deep-Learning-Based Classification of Digitally Modulated Signals Using Capsule Networks and Cyclic Cumulants. _Sensors_ **2023** , _23_ , 5735. [CrossRef] [PubMed] 

3. Kumar, A.; Majhi, S.; Gui, G.; Wu, H.-C.; Yuen, C. A Survey of Blind Modulation Classification Techniques for OFDM Signals. _Sensors_ **2022** , _22_ , 1020. [CrossRef] [PubMed] 

4. Zhu, Z. _Automatic Classification of Digital Communication Signal Modulations_ ; Brunel University: London, UK, 2014. 

5. Hameed, F.; Dobre, O.; Popescu, D. On the Likelihood-Based Approach to Modulation Classification. _IEEE Trans. Wirel. Commun._ **2009** , _8_ , 5884–5892. [CrossRef] 

6. Muhlhaus, M.S.; Oner, M.; Dobre, O.A.; Jondral, F.K. A low complexity modulation classification algorithm for MIMO systems. _IEEE Commun. Lett._ **2013** , _17_ , 1881–1884. [CrossRef] 

7. Moser, E.; Moran, M.K.; Hillen, E.; Li, D.; Wu, Z. Automatic Modulation Classification via Instantaneous Features. In Proceedings of the 2015 National Aerospace and Electronics Conference (NAECON), Dayton, OH, USA, 15–19 June 2015. [CrossRef] 

8. Liu, P.; Shui, P. A New Cumulant Estimator in Multipath Fading Channels for Digital Modulation Classification. _IET Commun._ **2014** , _8_ , 2814–2824. [CrossRef] 

9. Al-Habashna, A.; Dobre, O.A.; Venkatesan, R.; Popescu, D.C. Second Order Cyclostationarity of Mobile WiMAX and LTE OFDM Signals and Application to Spectrum Awareness in Cognitive Radio Systems. _IEEE J. Sel. Top. Signal Process._ **2012** , _6_ , 26–42. [CrossRef] 

10. Latif, G.; Iskandar, D.N.; Alghazo, J.M.; Mohammad, N. Enhanced MR Image Classification Using Hybrid Statistical and Wavelets Features. _IEEE Access_ **2019** , _7_ , 9634–9644. [CrossRef] 

11. Wang, H.; Wu, Z.; Ma, S.; Lu, S.; Zhang, H.; Ding, G.; Li, S. Deep Learning for Signal Demodulation in Physical Layer Wireless Communications: Prototype Platform, Open Dataset, and Analytics. _IEEE Access_ **2019** , _7_ , 30792–30801. [CrossRef] 

19 of 19 

_Sensors_ **2023** , _23_ , 9467 

12. Chirov, D.S.; Vynogradov, A.N.; Vorobyova, E.O. Application of the Decision Trees to Recognize the Types of Digital Modulation of Radio Signals in Cognitive Systems of HF Communication. In Proceedings of the 2018 System of Signal Synchronization, Generating and Processing in Telecommunications (SYNCHROINFO), Minsk, Belarus, 4–5 July 2018. [CrossRef] 

13. Aslam, M.W.; Zhu, Z.; Nandi, A.K. Automatic Modulation Classification Using Combination of Genetic Programming and KNN. _IEEE Trans. Wirel. Commun._ **2012** , _11_ , 2742–2750. [CrossRef] 

14. LeCun, Y.; Bengio, Y.; Hinton, G. Deep Learning. _Nature_ **2015** , _521_ , 436–444. [CrossRef] [PubMed] 

15. Rajendran, S.; Meert, W.; Giustiniano, D.; Lenders, V.; Pollin, S. Deep Learning Models for Wireless Signal Classification with Distributed Low-Cost Spectrum Sensors. _IEEE Trans. Cogn. Commun. Netw._ **2018** , _4_ , 433–445. [CrossRef] 

16. Elsagheer, M.M.; Ramzy, S.M. A hybrid model for automatic modulation classification based on residual neural networks and long short-term memory. _Alex. Eng. J._ **2022** , _67_ , 117–128. [CrossRef] 

17. Hu, S.; Pei, Y.; Liang, P.P.; Liang, Y.-C. Robust Modulation Classification under Uncertain Noise Condition Using Recurrent Neural Network. In Proceedings of the 2018 IEEE Global Communications Conference (GLOBECOM), Abu Dhabi, United Arab Emirates, 9–13 December 2018. [CrossRef] 

18. Szegedy, C.; Liu, W.; Jia, Y.; Sermanet, P.; Reed, S.; Anguelov, D.; Erhan, D.; Vanhoucke, V.; Rabinovich, A. Going Deeper with Convolutions. In Proceedings of the 2015 IEEE Conference on Computer Vision and Pattern Recognition (CVPR), Boston, MA, USA, 7–12 June 2015. [CrossRef] 

19. He, K.; Zhang, X.; Ren, S.; Sun, J. Deep Residual Learning for Image Recognition. In Proceedings of the 2016 IEEE Conference on Computer Vision and Pattern Recognition (CVPR), Las Vegas, NV, USA, 27–30 June 2016. [CrossRef] 

20. Peng, S.; Jiang, H.; Wang, H.; Alwageed, H.; Yao, Y.-D. Modulation Classification Using Convolutional Neural Network Based Deep Learning Model. In Proceedings of the 2017 26th Wireless and Optical Communication Conference (WOCC), Newark, NJ, USA, 7–8 April 2017. [CrossRef] 

21. Peng, S.; Jiang, H.; Wang, H.; Alwageed, H.; Zhou, Y.; Sebdani, M.M.; Yao, Y.-D. Modulation Classification Based on Signal Constellation Diagrams and Deep Learning. _IEEE Trans. Neural Netw. Learn. Syst._ **2019** , _30_ , 718–727. [CrossRef] [PubMed] 

22. Wu, P.; Sun, B.; Su, S.; Wei, J.; Zhao, J.; Wen, X. Automatic Modulation Classification Based on Deep Learning for Software-Defined Radio. _Math. Probl. Eng._ **2020** , _2020_ , 2678310. [CrossRef] 

23. Dileep, P.; Das, D.; Bora, P.K. Dense Layer Dropout Based CNN Architecture for Automatic Modulation Classification. In Proceedings of the 2020 National Conference on Communications (NCC), Kharagpur, India, 21–23 February 2020. [CrossRef] 

24. Wang, T.; Yang, G.; Chen, P.; Xu, Z.; Jiang, M.; Ye, Q. A Survey of Applications of Deep Learning in Radio Signal Modulation Recognition. _Appl. Sci._ **2022** , _12_ , 12052. [CrossRef] 

25. Tunze, G.B.; Huynh-The, T.; Lee, J.-M.; Kim, D.-S. Sparsely Connected CNN for Efficient Automatic Modulation Recognition. _IEEE Trans. Veh. Technol._ **2020** , _69_ , 15557–15568. [CrossRef] 

26. Kim, S.-H.; Kim, J.-W.; Doan, V.-S.; Kim, D.-S. Lightweight Deep Learning Model for Automatic Modulation Classification in Cognitive Radio Networks. _IEEE Access_ **2020** , _8_ , 197532–197541. [CrossRef] 

27. Mumtaz, M.Z.; Khurram, M.; Adnan, M.; Fazil, A. Autonomous Modulation Classification Using Single Inception Module Based Convolutional Neural Network. In Proceedings of the 2021 International Bhurban Conference on Applied Sciences and Technologies (IBCAST), Islamabad, Pakistan, 12–16 January 2021. [CrossRef] 

28. Szegedy, C.; Vanhoucke, V.; Ioffe, S.; Shlens, J.; Wojna, Z. Rethinking the Inception Architecture for Computer Vision. In Proceedings of the 2016 IEEE Conference on Computer Vision and Pattern Recognition (CVPR), Las Vegas, NV, USA, 27–30 June 2016. [CrossRef] 

29. Srinivasan, S.; Kavitha, M.; Rani, G.V.; Manoharan, L.; Terence, E.; Siva, A.V. Implementation of Digital Modulation Techniques in High-Speed FPGA Board. In Proceedings of the 2023 Second International Conference on Electronics and Renewable Systems (ICEARS), Tuticorin, India, 2–4 March 2023; pp. 21–26. [CrossRef] 

30. Husnain, M.; Missen, M.M.S.; Mumtaz, S.; Luqman, M.M.; Coustaty, M.; Ogier, J.-M. Visualization of High-Dimensional Data by Pairwise Fusion Matrices Using t-SNE. _Symmetry_ **2019** , _11_ , 107. [CrossRef] 

**Disclaimer/Publisher’s Note:** The statements, opinions and data contained in all publications are solely those of the individual author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to people or property resulting from any ideas, methods, instructions or products referred to in the content. 

