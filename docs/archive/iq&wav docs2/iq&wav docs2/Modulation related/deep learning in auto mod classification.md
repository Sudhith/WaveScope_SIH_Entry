

<!-- Start of picture text -->
SIGNAL<br>PROCESSING<br>M4<br><!-- End of picture text -->





<!-- Start of picture text -->
PGSYDSYD<br>aNEOSCokEOSCokCok<br>ia<br>ELSEVIER<br><!-- End of picture text -->

PGSYDSYD aNEOSCokEOSCokCok ia ELSEVIER 

**e** ee reer eee eee 

eeeee 





_Signal Processing 242 (2026) 110444_ 

signal extension, which can achieve super-resolution distance and angle estimation in complex multi-target scenes [142–144]. In addition, coherent radar networking and DL assisted imaging technology have further promoted the development of next-generation radar perception capabilities [145,146]. In addition, AMC is helpful to identify the potential communication threats and network attacks, thereby ensuring the security of devices [14–116]. In general, AMC has a broad application prospect and has become a research focus in the field of wireless communication, which is beneficial for improving the communication efficiency and security of huge device networks. 

In the actual communication process, AMC faces a series of serious challenges, including interference from unknown and variable signal parameters (e.g., signal-to-noise ratio (SNR), channel gain, symbol rate, carrier frequency offset, carrier phase offset, and timing error) [15–19], the selection of appropriate signal representations (e.g., temporal in-phase and quadrature (I/Q) signals, spectrum, and constellation) [20–22], the design of robust features (e.g., kurtosis, high-order cumulants, and cyclostationarity) [23,24], etc. The signal parameters directly affect the expert knowledge learning of discriminative models, thus determining the AMC accuracy, particularly when faced with the classification of high-order modulation schemes like 32QAM and 64QAM [25]. Appropriate signal representations need to be designed to complement the different structures to leverage the learning capability of models driven by data or knowledge. Unlike the end-to-end deep learning models, the traditional machine learning models are necessary to develop specialized features for various modulation schemes. In this case, suitable features are critical to achieve satisfactory AMC accuracy but have the limitation of application scope, i.e., they cannot be applied to other unknown modulation schemes that may exist in space. 

At present, typical AMC methods are mainly divided into the following three categories: likelihood-based (Lb) methods, featurebased (Fb) methods, and deep learning (DL) methods. The Lb methods treat the AMC problem as a multi hypothesis testing problem and obtains the most probable classification results by estimating likelihood probability, including average likelihood ratio test (ALRT) [26,27], generalized likelihood ratio test (GLRT) [28], hybrid likelihood ratio test (HLRT) [29], and some other variants [64–66]. Although Lb methods provide the optimal solution in the Bayesian sense, they are usually difficult and computationally expensive to obtain analytic solutions. In addition, the mismatch between the prior probability and the likelihood function in complex practical applications usually leads to the failure of Lb methods. Moreover, the MLE method requires precise modeling of signal parameters, including carrier frequency, phase offset, and symbol rate. However, these parameters in actual signals are often unknown and dynamically changing, leading to model assumptions that do not match the actual situation. To deal with unknown parameters, Lb usually needs to search all possible combinations, resulting in extremely high computational complexity and difficulty in meeting real-time requirements. The Lb method is usually based on specific signal models (such as linear modulation signals under Gaussian noise), making it difficult to distinguish between multiple modulation types in practical 

environments. 

From a pattern recognition point of view, Fb methods first manually extract the essential features of received signals, then design a classifier to fit the features and output the classification results from candidate modulation schemes. Commonly used artificial features include highorder cumulants [30], cyclic spectrum [31], intrinsic mode functions (IMFs) [32], peak [33], and peak interval [67]. A series of machine learning (ML) classifiers are designed and adopted, such as the support vector machine (SVM) [34], random forest (RF) [35], decision tree (DT) [36], hidden Markov model (HMM) [37], and k-nearest neighbour (KNN) [68]. To avoid the failure of a single model in some cases, model ensemble [69–71] is introduced to enhance the robustness of modulation recognition systems. Fb methods can be more intuitive, but require massive expert knowledge to design appropriate features for various candidate modulation schemes. In fact, the single artificial feature is 

challenging to apply to increasingly complicated and diverse modulation schemes. Besides, the frequent variations in practical communication environments result in the drastic degradation of AMC accuracy achieved by Fb methods. On the other hand, the design of classifiers directly determines if they can successfully utilize the advantages of discriminative features, and thus needs to be carefully considered [38 In this case, the separation of artificial features and ML classifiers brings additional workload. The bottleneck of traditional machine learning lies in the design of effective features, which is prone to failure when facing imbalanced data. In addition, the scalability of traditional methods is difficult to meet the increasingly complex modulation schemes. 

By extracting and classifying features automatically, the end-to-end DL based methods [39,40] can be well suited to distinguish various modulation schemes. As the typical heavily over-parameterized machine learning model, DL methods achieve a strong nonlinear fitting capability by stacking nonlinear activations, and thus is able to learn implicit expert knowledge from big data. Furthermore, DL methods exhibit superior generalization capability in practical applications, i.e., the robustness to changing communication scenarios and environments. In addition, deep learning models can automatically adapt to changes in signal parameters (such as carrier frequency offset, phase offset, etc.) by learning big data, reducing the dependence on accurate parameter estimation. Deep learning models can learn features that are robust to noise and interference, thereby improving recognition performance in complex environments. As the training data increases, the performance of deep learning models usually continues to improve, while traditional methods have limited performance improvement when the amount of data increases. It is worth noting that prior knowledge in the field of signal processing can be integrated into deep learning models to further improve performance. In Fig. 1, we have summarized the cornerstone methods for AMC from the three aspects mentioned above. 

For the AMC task, various signal representations have been studied for learning potential mappings between samples and modulation schemes, and thus the specialized network models have been gradually developed. In addition to the conventional DL model structures such as AlexNet [41], GoogleNet [42], and ResNet [43] that are directly transferred from the task of image classification, more and more specialized DL models are being designed for AMC, including convolutional neural networks (CNNs) [44–46,72–75], graph neural network (GNN) [47,48 long short term memory (LSTM) [49,50,77–80], capsule networks [51, 52], transformers [53,54,81–85], and hybrid DL models [55,56,86–90 Besides, to eliminate the adverse effects caused by changes in environmental parameters such as channel effects, the regularization strategies have also been introduced into the optimization process of the loss function to assist in the cross scenario application of domain knowledge. Data acquisition is a key issue faced by DL models. The generative adversarial network (GAN) can generate realistic signal for data augmentation, improve the generalization ability of the model, and is suitable for modulation classification tasks in data augmentation or semi supervised learning scenarios. Various GAN models have gradually been developed to learn data structures more realistically, such as conditional GAN [117], SS-VAEGAN [118], mixture GAN [119], multi-objective GAN [120], etc. Moreover, the discriminator of GAN can learn the effective features of the signal for modulation recognition. At present, the research is gradually transitioning from simulated signals to actual measurements. AMC with limited resources and computing power poses new challenges to the deployment and application of DL models, such as model complexity [57,58] and inference speed [59]. Thus, the AMC performance of different deep learning methods in practical applications needs to be comprehensively evaluated. 

In this paper, we present a comprehensive survey of recent advances in AMC technology from the perspective of the DL enabled approaches, emphasizing the important steps between expert knowledge learning and input-output mapping. We first introduce mainstream DL model structures and discuss their critical modules, including strengths and weaknesses. Then we review the regularization techniques employed in 

2 

> _X. Tian et al.                                                                                                                                                                                                                                     Signal Processing 242 (2026) 110444_ 

|ALRT<br>• Su et al. [26]<br>• Beidas et al. [27]<br>GLRT<br>• Huan et al. [28]<br>Log-likelihood<br>based (Lb) methods|Artificial<br>features<br>Feature base<br>method<br>High order<br>cumulant<br>• Wu et al. [30]|ML classifiers<br>d (Fb)<br>s<br>SVM<br>• Sengur [34]<br>r|Signal<br>epresentations<br>I/Q representation<br>• Abdel et al. [91]|AMC meth<br>CNNs<br>Typical CNN<br>• Tekbıyık et al. [44]|ods<br>D<br>RNNs<br>Typical LSTM<br>• Hu et al. [49]|eep learning (DL)<br>methods<br>GNNs<br>AvgNet<br>• Xuan et al. [47]|Transformers<br>Typical model<br>• Cai et al. [53]|Hybrid DL<br>models<br>CNN-LSTM<br>• Zhang et al. [55]|Regularization<br>techniques<br>Explicit form<br>• Zheng et al. [96]<br>• Wang et al. [97]<br>|
|---|---|---|---|---|---|---|---|---|---|
|<br>HLRT<br>• Ozdemir et al. [29]<br>ALRT-HLRT<br>• Zheng et al. [64]<br>QHLRT<br>|Cyclic spectrum<br>• Yan et al. [31]<br>IMFs<br>• Chen et al. [32]<br>Peak<br>• Kauppi et al. [33]|RF<br>• Chai et al. [35]<br>DT<br>• Luan et al. [36]<br>HMM<br>• Ghauri et al. [37]|Spectrum<br>• Yakkati et al. [93]<br>A/P representation<br>• Chang et al. [92]<br>Constellation<br>• Peng et al. [94]|Complex CNN<br>• Tu et al. [46]<br>SCNN<br>• Zhang et al. [45]<br>CDSCNN<br>• Xiao et al. [72]|SL-LSTM<br>• Chen et al. [50]<br>BiLSTM<br>• Hamza et al. [77]<br>Variants<br>• GRU Net [78]<br>• Two layer GRU|<br>GNN-FiLM<br>• Tonchev et al. [48]<br>QSGCNet<br>• Bai et al. [76]|MCformer<br>• Hamidi-Rad et<br>al. [54]<br>R-Transformer<br>• Liu et al. [82]<br>Variants<br>• MobileViT [83]|ConvLSTMAE<br>• Shi et al. [56]<br>LSTM-AE<br>• Ke et al. [86]<br>GrrNet<br>• Huang et al. [87]|• Wang et al. [98]<br>• Adversarial<br>regularization<br>[99]<br>Implicit form<br>• Zheng et al.<br>[100]<br>• Tang et al. [101]<br>• Wang et al. [102]<br>|
|• Hameed et al. [65]<br>LLF<br>• Ramezani et al.<br>[66]|Peak interval<br>• Marey and<br>Dobre [67]|KNN<br>• Aslam et al. [68]<br>Model ensemble<br>• Fu et al. [69]<br>• Gao et al. [70]<br>• Liu et al. [71]|Weighted<br>constellation<br>• Kumar et al. [95]|Variants<br>• MCNet [73]<br>• 3D CNN [109]<br>• Cascaded CNN<br>[74]<br>• Multi-scale<br>CNN [75]|<br>[79]<br>• Attention RNN<br>[80]||• MobileRaT [84]<br>• MSR<br>Transformer [85]|Other forms<br>• Incept-LSTM<br>[88]<br>• CTGNet [89]<br>• SB-IB CNN [90]|<br>• Hao et al. [103]|



**Fig. 1.** Cornerstone methods for AMC. 

the loss optimization processes of DL models. Finally, we compare and analyze the AMC performance of DL methods in terms of both classification accuracy and inference speed. In addition, we summarize key challenges and future trends of deep learning for AMC. Although many reviews [20,91,143,151,160] have been investigated, there is still a lack of theoretical profiling of the generalizability capability of DL enabled AMC methods. In this survey, we focus on inspiring and innovative work from the following aspects: signal representation, model structure, regularization technique, and generalization capability evaluation. 

This study adopts a systematic literature review method to ensure the comprehensiveness of the coverage and the reliability of the conclusions. To systematically review relevant research, we searched and screened literature from the past five years (2020–2025) based on keywords such as “AMC”, “DL”, “data representation”, “DL model structure”, and “regularization technique”. Through the multi-stage review process, we gradually transitioned from the title and abstract to the full manuscript, focusing on methods and results, and ultimately selected highly relevant literature that directly explores AMC technology based on deep learning, forming the analytical basis of this review. In DL based AMC methods, data representation, model structure, and regularization techniques together constitute the core three elements for improving model performance. Data representation converts raw signals into information forms that are more suitable for deep network processing, which is the cornerstone of feature extraction. The model structure determines how to hierarchically and efficiently learn discriminative features from data, which is the key to achieving high classification accuracy; Regularization techniques ensure strong generalization ability of the model under unknown signals and complex channel conditions by suppressing overfitting. These three elements jointly promote the transition of AMC from theoretical analysis to practical applications. 

The rest of the survey is organized as follows. We first give the problem formulation in Section 2. Then we review the DL methods driven by various data representations in Section 3. A series of regularization techniques in AMC are presented in Section 4. Performance comparison of various DL methods is summarized in Section 5. Current key challenges and future research directions are discussed in Section 6. Finally, the conclusion is summarized in Section 7. 

# **2. Problem formulation** 

Modulation classification can be regarded as a multi classification problem. Its goal is to design a model to determine the modulation mode adopted by the baseband signal sample, assuming that there is a pre- 

defined set containing _K_ possible modulation methods _C_ = { _c_ 1 _, c_ 2 _,_ … _, cK_ }, Build a mapping function _F_ for baseband signal samples **r** and assign it to the most likely category in the set _C_ . 

In the paradigm of deep learning, _F_ is a neural network model parameterized by a large number of trainable parameters _θ_ . The goal of _⌢_ the model is for a given received signal _ri_ , Find the modulation class _y i_ that maximizes the posterior probability _P_ ( _y_ | **ri** ; _θ_ ), as shown by 



where **r** _i_ is the _i_ th signal sample, typically represented as a sequence of in-phase/quadrature components, with _y_ representing one of the modulation schemes in the set _C_ . For a training dataset containing N samples, the overall objective function can be expressed as 



where _yi,k_ is an indicator variable. If the real category of the sample **r** _i_ is _ck_ , the value is 1, otherwise its value is 0. _yi,k_ is the one-hot label of the sample **r** _i_ belongs to category _ck_ . The probability of Ω( _θ_ ) is the regularization term used to punish the model complexity, and _λ_ is the regularization coefficient used to balance the trade-off between empirical risk and model complexity. 

Then we introduce several typical wireless communication models, including the single-input single-output (SISO), multiple-input multipleoutput (MIMO), and orthogonal frequency division multiplexing (OFDM). The antenna and channel configurations of each wireless communication model are shown in Fig. 2. 

# _2.1. SISO_ 

SISO is a traditional configuration used for radio broadcasting, television broadcasting, and first-generation cellular telephones. SISO is especially suitable for 1-on-1 communication scenarios, which can maintain clear and effective communication of information. It is also applicable to linear communication that requires a specific order. For the SISO system, the received radio signal _r_ stored in the in-phase/ quadrature (I/Q) format can be expressed as 



where _h_ represents the channel gain following specific distributions like Rayleigh [60] or Rician [61], and _K_ is the total number of signal symbols. _f_ and _φ_ denote the carrier frequency offset (CFO) and carrier phase 

3 

> _X. Tian et al.                                                                                                                                                                                                                                     Signal Processing 242 (2026) 110444_ 



<!-- Start of picture text -->
Symbol<br>Modulator DAC Receiver ADC AMC Demodulator<br>generator Channel<br>(a) SISO<br>Symbol Modulator Reshape DAC Receiver ADC AMC Demodulator<br>generator<br>Channel<br>(b) MIMO<br>I<br>S P D<br>D C<br>/ / A Receiver ADC AMC Demodulator<br>F P<br>P S C<br>T<br>Channel<br>(c) OFDM<br>ge S<br>n y<br>m<br>b<br>otarer lo Modulator Reshape<br><!-- End of picture text -->

**Fig. 2.** Configuration of wireless communication models. DAC: digital-to-analog converter, ADC: analog-to-digital converter, S/P: serial-to-parallel, P/S: parallelto-serial. 

offset (CPO), respectively. Due to the ease of synchronization in SISO systems, timing errors are usually ignored. _sc_ ( _k_ ) is the _k_ -th symbol generated by _c_ -th modulation scheme in which _c_ = 1, 2, …, _C_ and _C_ is the total number of candidate modulation schemes. In AMC, our goal is to automatically identify the modulation scheme of the received signal from _C_ candidate modulation schemes. 

# _2.2. MIMO_ 

MIMO refers to a wireless system with multiple transmitting and receiving antennas, which is able to fully utilize the spatial characteristics of wireless channels and thereby improve communication performance [62]. By using multiple antennas for propagation and reception, MIMO can utilize channel diversity to counteract interference and fading during propagation, improving communication quality and reliability. For the typical MIMO system with _Nta_ transmitting antennas and _Nra_ receiving antennas ( _Nta_ ≤ _Nra_ ), the received signal without any CFO and CPO at the _k_ -the observation moment can be expressed as 



where **_s_** _c_ ( _k_ ) = [ _s_<sup>1</sup> _c_<sup>(</sup><sup>_k_)</sup><sup>_,s_2</sup> _c_<sup>(</sup><sup>_k_)</sup><sup>_,...,sN_</sup> _c_<sup>_ta_(</sup><sup>_k_)</sup> ] is the modulated baseband signal with size of _Nta_ × 1. **_H_** represents the flat fading and timeinvariant channel, and it follows the circularly symmetric complex normal distribution with zero mean and unit variance under ideal conditions. 

# _2.3. OFDM_ 

OFDM is a type of multi carrier transmission [62,63], where multiple carriers are orthogonal to each other and can efficiently utilize spectrum resources. Therefore, OFDM is suitable for high-frequency communication systems with high-speed data transmission requirements. In addition, OFDM can effectively resist the frequency selective fading by dividing the total bandwidth into several narrowband subcarriers. Specially, for an OFDM system containing _K_ 0 subcarriers, the received signal of _i_ th OFDM symbol over a frequency-selective fading channel can be expressed as 



where 



In the above equations, _~~s~~ i_ ( _k_ ) is the transmitted baseband signal, _si_ ( _k_ ) is the sample of an _i_ th OFDM symbol that generated using _K_ -point inverse discrete Fourier transform (IDFT), _Si_ ( _k_ ) is the modulated information of _i_ th OFDM symbol, and _Si_ ( _k_ ) represents the modulated signal where _K_ 0 = _K_ / _ρ_ and _ρ_ is the oversampling factor. _τ_ dnotes the timing offset. _Z_ is the zeros padding vector of length _K_ 0 ( _ρ_ − 1). The cyclic prefix (CP) of length _Ncp_ is added in front of the sample _si_ ( _k_ ) for mitigating the impact of inter symbol interference. 

Under three communication systems, parameters such as carrier frequency, phase offset, and symbol rate of signals can be unknown and dynamically vary, affecting the modulation classification accuracy. Under low SNR conditions, the modulation classification accuracy of a single signal is easily affected by noise [121,122]. In MIMO systems, the received signal is a mixture of multiple signals, so the signal separation (such as blind source separation [123] or channel estimation [124]) is required first, which increases the difficulty of modulation classification. Due to the orthogonality between subcarriers in OFDM being easily affected by frequency offset and phase noise, it may lead to inter subcarrier interference [125,126]. The cyclic prefix in OFDM signals may also interfere with feature extraction, and solutions that can ignore or utilize cyclic prefixes need to be designed. Besides, the amplitude dynamic range of OFDM signals is relatively large, which may affect the stability of feature extraction [133]. 

# **3. Review of DL methods for AMC** 

As a severely hyper-parametric model, deep learning has achieved strong fitting ability through densely stacked nonlinear activations, thus enabling well generalization in pattern recognition tasks like AMC. The overall process of deep learning methods for AMC is shown in Fig. 3. Firstly, a specific deep learning model includes structure, connection, and hyper-parameters that are initialized. Then appropriate signal representations are fed into the deep learning model to help update weights. In the forward propagation process, a mapping from signal 

4 

_Signal Processing 242 (2026) 110444_ 

_X. Tian et al._ 



<!-- Start of picture text -->
Radio signals<br>Representations<br>DL model<br>initialization<br>Forward Back<br>Training samples<br>propagation propagation<br>Validation No<br>Convergence<br>samples<br>Yes<br>Forward<br>Test samples<br>propagation<br>AMC evaluation<br><!-- End of picture text -->

**Fig. 3.** The overall process of deep learning methods. 

representation to modulation scheme can be established. During the back propagation process, the stochastic gradient descent (SGD) method [108] is used to guide the optimization of the objective function. Finally, the converged model is used to determine the modulation scheme of the received signal. Obviously, DL avoids designing artificial features for specific modulation scheme, and thus can be better suited for all kinds of complex communication scenarios. 

# _3.1. Signal representation_ 

The signal representation directly affects the extraction of key features reflecting response modulation schemes, which is crucial for the development of deep learning. Different signal representations in the time and frequency domains determine the application of different types of deep learning structures. Therefore, we first review the popular signal representation applied in deep learning. 

# _3.1.1. I/Q temporal sequence_ 

I/Q modulation [91] is a technique that converts digital signals into analog modulation signals, for efficient transmission, by dividing the signal into two orthogonal components, i.e., the real part (I) and the imaginary part (Q). In this case, the spectrum of the signal is dispersed across different frequency bands, improving spectrum utilization efficiency. Due to the orthogonality of each component, the I/Q modulated signal has the capability to suppress interference from adjacent channels, making it suitable for complex channel environments such as multipath propagation and frequency selective fading. I/Q representations are often directly utilized in DL models that excel at processing temporal radio signals, such as LSTM and Transformer. 

For a received I/Q signal _r_ in wireless communication system, it can be expressed as 



where _rI_ ( _k_ ) and _rQ_ ( _k_ ) represent in-phase component and quadrature component respectively, and can be computed by 





In some typical DL works, I/Q signals in the form of [ _rI rQ_ ] are directly fed into the model to learn the discriminative features of modulation schemes. For instance, one study shows that at a 0 dB SNR, the classification accuracy of a CNN model using I/Q sequences for highorder modulations like 16QAM and 64QAM can be below 70 %, but it can exceed 90 % when the SNR increases to 10 dB, demonstrating its performance dependency on the noise level [131]. As the most primitive representation, I/Q signals require DL models to automatically extract the frequency domain information, which may be the weakness of DL. DL is hard to achieve a precise frequency domain analysis, so it is necessary to apply signal preprocessing methods such as FT and wavelet transform. 

# _3.1.2. A/P temporal sequence_ 

To enhance the signal’s expressive power, the amplitude ( _A_ ) and phase ( _P_ ) information [92] are calculated as inputs [ _rA rP_ ] for DL models and can be defined as 





In addition to a single application of I/Q or A/P representations, some works also concatenate them together as complementary to each other in the form of [ _rI rQ rA rP_ ], helping DL further extract more robust features. Compared to exclusively using I/Q data, the fusion of amplitude and phase features can improve the model’s average classification – accuracy by approximately 2 4 % within a SNR range of 0 dB to 10 dB, particularly excelling in distinguishing PSK series modulation signals [132]. Similar to I/Q representation, A/P representation requires a high temporal processing capability of DL models. 

# _3.1.3. spectrum_ 

The information behind the modulation schemes can be reflected by the frequency and phase in the spectrum, making it more suitable for deep learning model structures like VGGNet and ResNet transferred from the image classification tasks. Taking FT as an example [93], the amplitude spectrum _AS_ and phase spectrum _PS_ of the signal can be calculated by _AS_ = √real<sup>2</sup> [ _R_ ]+imag<sup>2</sup> [ _R_ ] (14) 



where _R_ is the FT results. Typically, the dual channel representation [ _AS; PS_ ] can be used for training DL models. The spectrum representation exhibits better robustness in dealing with various channel damages, especially CFO. The quantitative analysis indicates that when there is a –8 significant CFO, AMC methods based on spectrograms can achieve a 5 % improvement in classification accuracy compared to methods based on raw I/Q sequences [43]. It is worth noting that although relying on DL models to mine frequency domain information can be avoided, FT still has a series of hyper-parameters that need to be reasonably set, including the window function, window size, hop size, sampling period, and sampling point. Inappropriate hyper-parameters may lead to adverse effects. It is necessary to consider the task complexity to choose appropriate signal representation. 

# _3.1.4. constellation diagram_ 

In analog modulation schemes, changes in carrier parameters (e.g., amplitude, frequency, and phase) are continuous. By comparison, the variation of these carrier parameters is determined by discrete digital signals in digital modulation schemes. The constellation diagram [94] describes the distribution of symbol points, which is intuitive for determining the bit error rate of modulation schemes. For a received signal _r_ , each symbol can be estimated and plotted in the plane as a 

5 

_Signal Processing 242 (2026) 110444_ 

_X. Tian et al._ 

constellation diagram **_C_** , which can be expressed as a mapping function _m_ (⋅), i.e., 



As a two-dimensional image, constellation diagrams can be better analyzed by specific DL models such as CNN to explore the correlation between symbols. Utilizing constellation diagrams as model inputs offers a distinct advantage in the classification of high-order modulation schemes. Research has demonstrated that at an SNR of 10 dB, a lightweight CNN model can achieve a stable recognition accuracy of over 95 % for 16QAM and 64QAM by analyzing constellation features [73]. 

# _3.1.5. Weighted constellation_ 

As the number of symbols in the constellation diagram of high-order modulation increases, the distance between symbols begins to decrease. The increasingly dense symbols are easily affected by noise and distortion, leading to errors. Therefore, density weighted constellations [95] are proposed to replace traditional constellation maps. To avoid the impact of symbol overlap, the density weighted constellation diagram is updated to 



where _d_ [⋅] computes the density of each symbol. As a representation of images, spectrum and constellation diagrams test the spatial feature extraction ability of the model, making it more suitable for CNNs. 

# _3.1.6. Data fusion strategies_ 

To enhance the role of feature representations, the multimodal fusion strategy combining different signal domains is being explored. These methods use complementary information from different inputs, such as I/Q sequences and corresponding spectrum or constellation [150,151]. Early fusion combines the original input before feature extraction to create a single comprehensive representation. In contrast, late fusion combines the outputs of models trained separately on each mode. Han et al. [152] proposed a fusion scheme combining two frequency-domain features extracted by CNN and SAE respectively, as well as time-domain statistical features such as instantaneous amplitude and phase statistics and high-order cumulants, which achieved a classification accuracy of 99.8 % under the condition of 0 dB SNR. Researches demonstrate that stitching features from different modes after preliminary processing and before the final classification layer can 

usually provide a better balance, which can not only capture the correlation between modes, but also avoid the problems of high dimension and poor flexibility caused by early fusion. 

# _3.2. CNN_ 

As a typical model of DL, CNN excels at capturing contextual relationships in space. Due to the fact that the weight matrix is only connected to adjacent neurons, the parameters of CNN are sparse and can reduce the risk of overfitting. The convolution and pooling operations in CNN help to process targets of different scales, making them suitable for signals at different frequencies and sampling rates. To extract robust and discriminative signal features, a series of CNN structures have gradually been developed for AMC, as shown in Fig. 4. 

# _3.2.1. Typical CNN_ 

Kursat et al. [44] proposed the typical CNN structure for AMC, which is built by using an open-source machine learning library Keras. It involves four convolution and pooling layers terminated by two dense layers. To achieve optimal performance, the first layer of CNN used 256 convolution kernels, while the last layer only used 64 convolution kernels. As the layers increase, the number of convolution kernels, i.e., the number of channels, gradually decreases. The number of trainable parameters has reached 659,594. After each convolutional layer, the rectified linear unit (ReLU) activation function is used to achieve nonlinear transformation, as defined by 

_xout_ = ReLU( _xin_ ) = max(0 _,_ **_w_** _xin_ + **_b_** ) (18) 

where _xin_ and _xout_ are input and output of each convolutional layer, **_w_** and **_b_** are weights and bias, respectively. 

In the typical CNN, the max-pooling layer is used to reduce the dimensionality of the features output by hidden layers, but its applicability to temporal signals is still worth studying. In image classification tasks, the max-pooling layer helps to learn rotation invariance of objects, but the characteristics of temporal signals are significantly different from those of images. The Dropout [110] randomly removes a certain proportion of neurons to reduce the structural complexity of the model and suppress overfitting. In addition, it is worth noting that two fully connected dense layers are used to complete feature encoding and mapping to the output layer, resulting in the majority of trainable parameters being concentrated here rather than in the middle 



<!-- Start of picture text -->
Layer Size Layer Channel Layer Size<br>Input 2×128 Input 1 Input 2×128×1<br>Convolution 2×128×256 Conv 1, Conv 2 84 Convolution 2×64×32<br>Max-pooling 2×64×256 BN 1, BN 2 84 BN 2×64×32<br>Dropout 2×64×256 Residual block 84 Max-pooling 2×32×32<br>Convolution 2×64×128 Residual block 84<br>Convolution 2×16×64<br>Max-pooling 2×32×128 Convolution 168 BN 2×16×64<br>Dropout 2×32×128 Convolution 168<br>Max-pooling 2×8×128<br>Convolution 2×32×64 Max-pooling 168<br>Convolution 2×8×128<br>Max-pooling 2×16×64 Dropout 168<br>BN 2×16×64<br>Dropout 2×16×64 Convolution 256<br>Convolution 2×16×64 Convolution 256 Max-pooling 2×4×128<br>Convolution 2×2×256<br>Max-pooling 2×8×64 Max-pooling 256<br>Dropout 2×8×64 Dropout 256 BN 2×16×64<br>Flatten 1024 Convolution 512 Max-pooling 2×1×256<br>Dense 128 Flatten 512 Flatten 1×512<br>Dense 10 Dense 1, Dense 2 1×256, 1×11 Dense 1×2048<br>Softmax 10 Softmax 11 Softmax 1×11<br>(a)   (b)           (c)<br><!-- End of picture text -->

**Fig. 4.** Various CNN structures for AMC. (a) Typical CNN [44], (b) SCNN [45], and (c) Complex CNN [46]. 

6 

_Signal Processing 242 (2026) 110444_ 

_X. Tian et al._ 

convolutional layer. In other words, dense layers are one of the key reasons for overfitting in deep learning. 

Finally, the CNN calculates the probability of each category through a Softmax activation function, as given by 



where _y_<sup>_i_</sup> is the _i_ th component of the output from last layer. 

The typical CNN structure is migrated from image classification tasks without considering the characteristics of I/Q signals. Although it has achieved certain performance advantages compared to traditional methods, there is still room for further improvement. The inherent inductive bias of CNNs does not fully consider the unique physical characteristics of I/Q signals, which fundamentally limits its performance limit. For CNNs, spatial invariance takes priority over temporal dependence, and the key information of the modulated signal (such as continuous phase changes and frequency trajectories) is contained in the strict temporal relationship of I/Q sequences. The standard CNN lacks a clear phase preservation mechanism, and phase is the core dimension for distinguishing high-order modulations like QAM and PSK, which leads to insufficient robustness to phase noise at low SNRs. 

# _3.2.2. SCNN_ 

Zhang et al. [45] proposed a specially designed CNN (SCNN) with residual blocks to identify the modulation scheme of preprocessed radio signals. The first two convolutional layers are parallel to each other, to focus on extracting the horizontal and vertical features, in which kernels are narrow and comparably wide and short in shape, respectively. The residual block is designed to address the gradient vanishing problem during the training process. All the convolutional layers use ReLU as the activation function, due to its ease of differentiation. 

The convolutional layer in the residual block is followed by the batch normalization (BN) layer to accelerate model convergence. BN normalizes the data distribution by removing the mean before activation function, and normalizes the distribution of the data to a standard normal distribution. The input value of the activation function falls in the sensitive area of the function, which is the area with larger gradients, avoiding gradient vanshing and reduce the training time. BN can be calculated according to 



residual blocks to further enhance the knowledge learning ability of CNN, and improves the robustness and generalization of the model through the interference of Gaussian noise. 

# _3.2.3. Complex CNN_ 

Complex CNN [46] has a similar structure as typical CNN, consisting of convolutional layer, BN layer, max-pooling layer, and fully connected layer. However, the real valued model considers the real and imaginary parts of a signal as independent, while complex models can consider the correlation between the imaginary and real parts of a signal. In order to simulate complex arithmetic using real-valued arithmetic internally, Tu et al. set the first half feature maps **_A_** to represent the real components and the second half feature maps **_B_** to represent the imaginary parts. Considering the complex convolution kernels, i.e. weight matrix **_w_** = **_A_** + _i_ × **_B_** in CNN, the complex convolution can be defined as 



Correspondingly, the complex BN and comlex dense operations have also been redefined. According to the results reported in the paper, each complex-valued model’s performance is better than that of the corresponding real-valued models. A complex-valued model provides a more constrained system than that based on real numbers. However, the complex-valued CNN requires a higher computational complexity than typical CNN. As for the inference efficiency, the neural network compression techniques like quantization [111] and weight pruning [59] provides a solution to make the trade-off between computation costs, storage burden, and AMC accuracy. 

Complex convolution kernels can not only extract the amplitude response of features, but also accurately capture phase offsets, greatly enhancing the sensitivity and robustness of the model to phase information. In addition, the complex operation theoretically possesses richer representation capabilities, and the complex convolutional layer can learn transformations similar to rotation and scaling, which better match the fading and phase shift models experienced by signals in the channel, thus embedding valuable domain prior knowledge. The complexity and computational cost of complex models are usually higher than those of real networks of the same scale, and the design and optimization theory of complex activation functions is not yet as mature as that of real networks. However, complex CNNs represent a highly promising research direction, which approaches the theoretical upper limit of model performance by constructing network structures that are in line with the essence of the AMC problem, and is one of the key paths to achieving high-precision AMC systems. 

where 







where _M_ represents the batch size used for batch SGD training of CNN, _ε_ is a small constant used to prevent numerical explosions. Durning the SGD training process, the weights can be updated according to 



where _wt_ and _wt_ -1 are weights at _t_ -th and ( _t_ -1)-th training iterations, respectively. _L_ is the loss function such as the cross entropy. _α_ is the learning rate determining the step size. 

After the first fully connected layer, Gaussian noise is introduced to enhance the robustness of the CNN model. The experimental results are still output through the fully connected layer mapping using the softmax activation function. Overall, SCNN adopts a parallel structure and 

# _3.2.4. CDSCNN_ 

Traditional CNN models view two constituent components of complex-valued I/Q modulated signals as discrete real-valued inputs, causing structural phase damage to original signals and reducing the interpretability of CNN. Xiao et al. [72] proposed a complex-valued depthwise separable convolutional neural network (CDSCNN), which adopts complex operation units to enable automatic complex-valued feature learning specifically tailored for AMC. 

The authors conducted the theoretical analysis of CDSC from two aspects: parameter count and floating-point operation. Depthwise separable convolution achieves higher computational efficiency by splitting naive convolutions. It splits standard convolution into linear depth convolution and pointwise convolution, where depth convolution independently applies the convolution to each channel of the input, while pointwise convolution applies the 1 × 1 convolution to the output. Point by point convolution does not need to consider the spatial dimension of the input, so it can further reduce the parameters of the model. The feasibility of reducing complexity makes it a viable choice for industrial scenarios. Besides, developing an applicable complex activation function for complex-valued CNNs is a significant challenge. Actual design considerations need to strike a balance between bound- 

7 

_Signal Processing 242 (2026) 110444_ 

_X. Tian et al._ 

edness and analyticity. Usually, a common approach is to apply real valued activation functions to both real and imaginary components, i.e., the complex ReLU (CReLU) can be defined as 



where _xin_I_ and _xin_Q_ represent real and imagery parts of input, respectively. 

# _3.2.5. Variants_ 

There are also a large number of CNN variant models designed for AMC, such as MCNet [73], Cascaded CNN [74], Multi-scale CNN [75], and 3D CNN [109]. Among these variants, many new concepts have been considered and introduced that are worthwhile. 

The lightweight MCNet [73] is designed with specific convolutional blocks to simultaneously learn spatiotemporal signal correlation through different asymmetric convolution kernels. These convolutional blocks are associated with skip connections to preserve more initial residual information on multi-scale feature maps and prevent vanishing gradient problems. MCNet contains 141,880 trainable parameters in total. Moreover, the network capacity and computational complexity can be diminished by reducing the number of M-blocks as well as kernels in convolutional layers. 

In Cascaded CNN [74], two-block CNNs are cascaded. The first network is used to classify modulation schemes of different categories, such as PSK and QAM, while another network is designed to recognize modulation schemes within higher-order classes, such as 16QAM and 64QAM. The sub-block networks are randomly combined during the training process, and the authors select the best combination for testing by considering classification accuracy and computational complexity. 

Yakkati et al. [75] first applied multi-scale analysis techniques to decompose radio signals into sub-band signals or patterns based on fixed boundary range empirical wavelet transform. Then, corresponding multi-scale CNN model is developed to complete the analysis of each sub band signal. Tanh activation function and cross entropy loss are used in the model. In the simulation, three types of communication channel conditions including Rayleigh, Rician, and Nakagamim with AWGN are considered. 

In [109], a 3D-CNN structure with three kinds of data augmentation techniques, including random zoomed in/out, random weak Gaussian blurring and random shift augmentation, are proposed to complete the AMC in both frequency and spatial domains. During the forward propagation, feature maps are created using 3D convolution kernels of size 3 × 3 × 3. After the BN layer, the exponential linear unit (ELU) activation is added to speedup training by pushing mean activations closer to 0. 

# _3.3. RNN_ 

Compared to CNN, RNN is capable of storing past information and is therefore adept at processing temporal sequences. Each neuron simultaneously receives information from both the previous and current moment, and this memory ability helps the model overcome short-term 

and long-term dependency issues. General structures of RNN and LSTM are shown in Fig. 5, in which **W, U** , and **V** represent the weight matrices from input to memory, from memory to memory, and from memory to output respectively, σ is the sigmoid activation function, ⊕ and ⊗ represent the element-wise addition and the element-wise multiplication respectively, _it, ft_ , and _ot_ denote the input, forget and output gates respectively, **W** i, **U** i, **W** f, **U** f, **W** o, and **U** o are weight matrices for transforming between input, memory and, output space, respectively. 

# _3.3.1. Typical LSTM_ 

Typical LSTM [49] is one kind of gated RNN with LSTM units. The memory unit and gating mechanism of LSTM enable it to better handle long-term dependency relationships. A typical LSTM model structure consists of the following modules. The input gate determines which information of the input sequence is updated and controls the amount of input by using the sigmoid activation function to output values ranging from 0 to 1. The forget gate can be used to determine how much information to retain from previous memory units and adpots the sigmoid activation function to generate a value within the range of (0, 1), and multiplied by the value at the corresponding position in the memory unit. The cell state is one of the core components of LSTM. It is responsible for saving and transmitting previous information, and deciding which information to remove and add from it. The output gate determines which parts of the memory unit will be sent to the next layer or as the final output. It enables the use of the tanh activation function to − generate a value within the range of ( 1, 1). At each moment, LSTM receives the current input and the hidden state from the previous moment as inputs, and controls the flow of information and memory updates through the gating mechanism. The input gate and forget gate determine whether to update the content of the cell state through calculations, while the output gate filters and outputs the information in the memory unit. The cell state of LSTM can store and transmit information for a long time, making it capable of processing long sequences. 

The cell state of LSTM allows for long-term storage and updating of information, and can remember important information from previous time steps, and transmit it to subsequent layers at appropriate times. The gating mechanism of LSTM allows the model to dynamically and selectively update and forget information based on the input context, thus possessing better sequence modeling ability. LSTM effectively alleviates the gradient vanishing problem in traditional RNNs through gating mechanisms, enabling better gradient propagation. LSTM can effectively handle and capture the dependency relationships between long sequences, which is crucial for sequence signal analysis tasks such as AMC, speech recognition and machine translation. However, due to the introduction of gating mechanisms, LSTM has a relatively high computational complexity, especially when dealing with longer sequences. Usually, LSTM models have a large number of parameters, which leads to high storage and computational requirements, especially in large-scale tasks. In addition, for smaller training datasets, LSTM carries the risk of overfitting, which requires appropriate regularization and data augmentation strategies to mitigate. 

In the AMC task, the temporal modeling capability of LSTM is 



<!-- Start of picture text -->
yt-1 yt yt+1<br>V V V<br>U U U U<br>h… ht-1 ht ht+1 h…<br>W W W<br>xt-1 xt-1 xt-1<br>(a)<br><!-- End of picture text -->



<!-- Start of picture text -->
ht<br>ct-1 ct<br>tanh<br>ft it ot<br>σ σ tanh σ<br>ht-1 Wf/Uf Wi/Ui Wc/Uc Wo/Uo ht<br>xt<br>(b)<br><!-- End of picture text -->

**Fig. 5.** General structure of (a) RNN and (b) LSTM. 

8 

> _X. Tian et al.                                                                                                                                                                                                                                     Signal Processing 242 (2026) 110444_ 

transformed into efficient identification of non-constant envelope modulation and memory modulation. For example, LSTM can assist in classification by combining the historical trajectory of their amplitude changes when identifying QAM signals. When demodulating CPFSK signals, the continuous phase variation is the perfect feature that LSTM can capture. Furthermore, LSTM can better cope with channel damage, i.e., it can learn time-varying damage patterns such as multipath fading and phase jitter that signals experience during transmission, and compensate them to a certain extent during feature extraction, thereby improving the model’s generalization ability. The current research direction is shifting from a single LSTM model to a hybrid architecture of CNN-LSTM, as well as exploring Transformer models with stronger global dependency modeling capabilities, in order to overcome their inherent performance bottlenecks while retaining the advantages of temporal analysis. 

# _3.3.2. SL-LSTM_ 

Chen et al. [50] proposed a single-layer LSTM (SL-LSTM) based on attention mechanism. In the first part of SL-LSTM, the signal embedding module is designed to enable the input to extract discriminative modulation information more comprehensively and accurately. Then the hidden state output is fed into the attention module, and weighting is applied to the hidden state to help LSTM capture temporal features of I/Q signals. In the process of applying DL to solve the AMC problem, long sequence data often affects training and lead to a decrease in classification accuracy and inference efficiency. SL-LSTM introduces attention mechanism to enable the objective function to converge faster, greatly saving the training time. Then embedding makes the input vector to more comprehensively and accurately contain the modulation information of the radio signal, thereby reducing the requirement for the model’s learning ability. Besides, the random erasing algorithm at the sample level is introduced to help SL-LSTM adapt to the increasingly complex wireless communication environment. 

# _3.3.3. BiLSTM_ 

In [77], Hamza et al. designed a chaotic oppositional satin bowerbird optimization (COSBO) with bidirectional LSTM (BiLSTM) model for AMC. Compared to typical LSTM, BiLSTM process sorts data from all forward and backward sources with two different hidden layers used to capture previous and future data accordingly. Afterwards, these two hidden states are connected to generate the final output. Traditional LSTM only considers the past information, while BiLSTM considers both past and future information at each time step, enhancing its modeling and representation capabilities for temporal data. Therefore, BiLSTM can more comprehensively capture contextual relationships in temporal sequences, helping to handle tasks related to symmetric and context elated tasks, and can help more accurately capture complex patterns and features in input sequences. 

# _3.3.4. Variants_ 

In addition to the above RNN models, there are also exists GRU Net [78], Two-layer GRU [79], and Attention RNN [80]. GRU Net is specifically designed for resource constrained IoT devices, with a memory usage of only 73.5kBytes, which is 51.74 % less than the reference model. In this work, the authors investigated how multiple parameters affect the classification accuracy, system complexity, and memory footprint of GRU Net, including the number of training samples, signal length, model depth, and number of units per layer. The conclusion provides useful insights for optimizing other types of DL models for resource constrained devices. Two-layer GRU [79] has two GRU layers and two dense fully connected layers. The GRU layer plays a role in feature extraction, while the dense layer acts as a classifier. The ReLU activation function is applied to two GRU layers. The final dense layer is accompanied by a softmax output layer, which achieves classification by counting the probability of each modulation. In [80], Li et al. introduced an attention based RNN recognition framework for classifying complex 

PRI modulation schemes under communication conditions with spurious pulse ratios. 

# _3.4. GNN_ 

GNN is a type of neural network model specifically designed for processing graph structured data. Unlike traditional deep learning models that mainly deal with vectors or matrices, GNN can extract features from the relationships between nodes and edges, and perform effective inference and learning on the graph. GNN captures the feature information of each node by learning its representation vector. Usually, the initial node representation can be the original feature vector of the node, which is then iteratively updated through a neural network model. GNN updates the representation of nodes based on the information of neighboring nodes. Each node aggregates its own features with the features of its neighboring nodes, and fuses this information to update its own representation. This process of neighbor aggregation can be achieved through information dissemination, where nodes obtain neighbor information through message passing and aggregation. GNN uses an update function to update the representation vector of nodes. This function takes into account the current representation vector of a node and the aggregated information of neighboring nodes, and generates a new representation vector. This update function can be a simple fully connected layer, or a more complex graph convolutional layer, gating unit, or loop unit, etc. In addition to learning node representations, GNN can also be used for graph level prediction. By aggregating and summarizing the entire graph structure, GNN can output the feature representation vector of the entire graph, which can be used for tasks such as attribute prediction, node classification, and graph generation. 

GNN can capture the relationships between nodes and the topological structure of graphs, making it advantageous in handling graph data such as social networks, recommendation systems, and molecular structures. Refine the representation of nodes through multiple rounds of message passing and aggregation. GNN is better at preserving the local features of the graph than traditional DL models. By adding network layers or adjusting aggregation methods, GNNs can easily process large and complex graph structured data. GNN also has some drawbacks. In multi-layer GNN, the representation of nodes may be overly aggregated or lose the original node information, leading to information loss or duplication issues during the learning process of the model. Moreover, GNN requires multiple iterations of message passing and aggregation operations, which requires high computational resources. It should be noted that GNN is not sensitive to changes in graph structure (such as node and edge additions and deletions), which results in the model needing to be retrained or adjusted to adapt to the new graph structure. 

Some typical GNN structures have been developed for AMC, such as AvgNet [47], GNN-FiLM [48], and QSGCNet [76]. The specific model structure is shown in Fig. 6. AMC needs to consider both the temporal and frequency characteristics of the signal, so it is necessary to design a more fine-grained graph structure that treats each signal sample as a node, and the connections between nodes represent the relationships between samples. This can better capture the spatiotemporal features of the signal. Different modulation schemes usually have different feature representations, and heterogeneous GNNs can be designed to learn different types of modulation features. It can model different node types and edge types to learn the feature representation of modulated signals more accurately. Wireless signals are usually dynamically changing, and dynamic GNN can capture the dynamic evolution process of signals by updating the graph structure at each time step. In addition, the reinforcement learning can be used to guide the learning process of GNN. By designing appropriate reward functions, GNN can more effectively learn the feature representation of modulated radio signals. In terms of generalization, adding noise, randomly deleting nodes or edges in the graph can be considered to increase data diversity. 

However, the performance of GNN is highly dependent on the quality 

9 

> _X. Tian et al.                                                                                                                                                                                                                                     Signal Processing 242 (2026) 110444_ 



**Fig. 6.** Typical structures of GNN. 

of the graph structure. How to construct an optimal graph for I/Q signals in AMC is a fundamental and unresolved problem. The current GNNs rely heavily on simple heuristic rules, such as based on temporal proximity or correlation between signal points. The introduction of such artificial priors is not only subjective, but also difficult to truly reflect the complex physical dependencies within the signal, and may even construct noisy and misleading graph structures. Future research requires a deeper integration of wireless communication theory to define graph structures. For example, the joint distribution of signals in timefrequency analysis or the inter symbol interference model based on specific modulation formats can be used to dynamically and physically interpretably generate graph connections, thereby replacing heuristic priors with structured priors. On the other hand, the strength of GNNs lies in capturing the global dependencies, but there are also crucial local structural features determined by the physical layer format in the 

modulated signal, such as the waveform within a symbol pulse. GNN is hard to naturally inherit the translational invariance of CNN, which is crucial for processing asynchronous or phase shifted signals. Exploring dynamic graph structure learning, rather than relying on fixed inputs, is the key to breaking through the limitations of human definitions. 

# _3.5. Transformer_ 

The Transformer model is a sequence modeling network based on self attention mechanism, which was first used in natural language processing. Its powerful sequence modeling capability has been successfully applied to AMC. For example, TDRA [153] for intelligent reflective surfaces, lightweight variants like [154], IQFormer [155] for multimodal fusion, and models combining CNN [156] and MAMC [157] are explored. The specific structure of self attention in Transformer is 

10 

> _X. Tian et al.                                                                                                                                                                                                                                     Signal Processing 242 (2026) 110444_ 

shown in Fig. 7. The input sequence and output sequence will go through an embedding layer, converting each word into an embedding vector. The Transformer model does not utilize the positional information of the sequence, so positional encoding is introduced to express the positional relationship of sequences. Position encoding is obtained by encoding position information into a fixed length vector and adding it to the word embedding vector. The attention mechanism can calculate the correlation between each word in the input sequence and other words, and assign different weights to each word based on the correlation. In order to enhance the expressive power and robustness of the model, Furthermore, transformer introduces the multiple parallel self attention mechanism, i.e., multi head attention mechanism. The encoder is responsible for converting the input sequence into a series of advanced feature representations, while the decoder uses feature representations to generate the output sequence. To help the Transformer train more easily, residual connections and layer normalization techniques are used in the Transformer. 

The Transformer can perform global parallel computing, avoiding sequential dependencies in RNN, thereby accelerating the training and inference process. Due to the introduction of self attention mechanism, Transformer can capture long-distance dependencies between different positions in the temporal sequence. The multi head attention mechanism can focus on input sequences from various perspectives, enhancing the model’s expressive power and robustness. While Transformer models exhibit remarkable performance, their inherent computational overhead poses a significant barrier to deployment on resource-constrained platforms, such as IoT terminals. To mitigate this issue, research has actively pursued lightweight Transformer structures [133]. Prominent strategies include model compression techniques like knowledge distillation and network pruning, alongside hybrid designs that integrate the local-feature extraction efficiency of CNNs to substantially reduce model complexity [134]. The viability of this approach is validated by models such as Mobile-Former, which achieve a considerable reduction in the number of weights and computational demand while maintaining competitive AMC accuracy, thereby enabling their application in communication-limited environments [135]. However, there are certain limitations to the positional encoding in Transformer, which may not accurately capture details in positional information. In addition, Transformer models typically require a large amount of training data to achieve good generalization performance. When the number of training data in a specific scenario is limited, overfitting may occur. Due to the lack of parameter sharing, the operational efficiency of the transformer is not efficient enough. 

# _3.6. Hybrid DL model_ 

In addition to various single models, a large number of hybrid models have been gradually developed to take advantage of each module. Hybrid deep learning models usually refer to models that combine different types of DL models or multiple DL technologies, which can improve the overall performance and generalization ability of the model. In a cascaded structure, different types of deep learning models are cascaded together in a certain order. For example, CNN can be used to extract target features first, and then the features can be fed into RNN for sequence modeling. This structure is suitable for scenarios where the input contains information from multiple levels and therefore requires different models to process it. In the fusion structure, the outputs of different types of deep learning models are fused together. Common fusion methods include connection, weighted fusion, etc. Some typical hybrid models include CNN-LSTM [55], ConvLSTMAE [56], LSTM-AE [86], GrrNet [87], Incept-LSTM [88], CTGNet [89], and SB-IB CNN [90]. The hybrid DL based AMC system is able to combine different types of DL models and fully utilize their advantages. For example, combining CNN and RNN can simultaneously process image and sequence data to complete time-frequency analysis of wireless signals; Combining Generative Adversarial Networks (GANs) and Variational Autoencoders (VAEs) can achieve better sample generation and latent representation learning, thus improve the generalization performance of AMC, and make it well applied in various complex communication scenarios. On the other hand, the design and tuning of hybrid DL models are relatively complex, due to consideration of information flow and parameter sharing between different models, as well as how to arrange the structure and components of the models reasonably. This not only requires solid theoretical knowledge, but also rich engineering application experience. The model combination can lead to an increase in the complexity and scale of the model, thus requiring more computational time and resources for training and inference. Due to the high structural complexity of mixed DL models, the interpretability and interpretability of the model often decrease, making it difficult to understand the decision-making process and results of the model, reducing the interpretability and credibility of the model. One of the future research directions is to explore the adaptive and self-combining capabilities of models, enabling them to automatically select and combine different types of models or sub models that are suitable for the current task and data, which will further improve the performance and adaptability of the model. Researchers also need to consider developing better multimodal fusion methods to better utilize the correlation and complementarity between different types of signals, and improve the 



**Fig. 7.** The self attention mechanism in Transformer. 

11 

> _X. Tian et al.                                                                                                                                                                                                                                     Signal Processing 242 (2026) 110444_ 

performance of the model in multimodal tasks. 

In order to address the “black box” nature of deep learning models, research is increasingly focusing on explainable artificial intelligence to improve model interpretability and guide architecture improvements [136]. The posterior interpretation method is a mainstream technique, including saliency maps, which can generate heatmaps on constellation maps and visualize the most critical symbol regions in classification decisions [137]. Feature attribution methods quantify the contribution of individual signal features and correspond model decisions to physical characteristics such as phase jumps, but the reliability of these methods still needs to be considered. Other technologies are dedicated to visualizing the internal mechanisms of models. For example, visualizing the initial convolutional kernel can reveal the underlying patterns and information features learned by the model [138–140,158]. In addition, t-SNE is used to project high-dimensional feature space onto a two-dimensional plane, intuitively diagnose learned class separability, and identify easily confused modulation types. For Transformer based models, attention visualization reveals which time segments of the signal the model prioritizes, thereby gaining a deeper understanding of its handling of long-range dependencies [141]. In summary, visualization tools provide critical feedback for debugging and optimizing the structure of deep learning models, but still lack strong direct correlation with performance and guidance on structure. 

# **4. Regularization technique in AMC** 

Although DL enabled methods perform well on identifying specific modulation schemes, the generalization capability across datasets and communication scenarios needs to be improved. DL models are sensitive to the distribution of training data. If there is a significant difference between the distribution of training and test data, the model may not be able to generalize well to unseen test data. For example, the distribution differences of modulated signals in different channels may lead to a significant decrease in AMC accuracy. In addition, there may be an imbalance in the number of samples for different modulation schemes in actual modulation recognition tasks, which can easily lead to the overfitting to common modulation schemes and insufficient generalization capability. At present, the commonly used method to evaluate the generalization ability of DL models is to observe their AMC performance under different communication conditions and even different datasets. 

In this section, we introduce the corresponding regularization techniques from both explicit and implicit perspectives. 

# _4.1. Explicit regularization_ 

Explicit regularization improves the generalization capability of the DL model by introducing regularization terms to constrain its optimization. Zheng et al. [96] designed a regularization factor by combining inter-class confrontation factor, global and dimensional divergence, which can help increase the inter-class distance and reduce the intra-class distance of samples. The improvement of decision boundary helps DL models to be well generalized on signals with various SNRs. In AMC tasks, there exists correlations between different modulation schemes. If the DL model overly relies on certain specific features, it will result in poor performance when dealing with unseen test data. To overcome this issue, Wang et al. [97] designed a channel optimization module that dynamically optimizes the connection between network neurons by inputting average pooling information from feature maps and intrinsic parameters of batch normalization layers, to enhance the model’s generalization capability. Wang et al. [98] found that traditional CNN based methods lack generalization under time-varying SNR conditions, as these methods are only trained on specific datasets and can only work under corresponding conditions. Multi-task learning based on knowledge sharing is used to improve DL generalization ability in different noise scenarios. Multiple CNN models with the same structure are trained for multiple SNR conditions, but the weights are shared 

with each other. Adversarial regularization [99] is carried out through virtual adversarial training, which can improve the robustness of the model to local perturbation conditional label distributions. In general, the explicit regularization methods intuitively constrain the model for better understanding [115]. 

In particular, Ali et al. [112] proposed a sparse constrained autoencoder for the AMC task. As an explicit regularization method, Kullback-Leibler (KL) divergence is adopted to constrain the sparsity of weights. The corresponding objective function can be updated to 



where 



In the above equations, _xi_ and _xi_ are input and reconstructed signals, respectively. _N_ denotes the total number of training samples. _β_ is the penalty coefficient of the constraint term. _ρ_ and _ρj_ are sparsity target value and average activation of the _j_ -th neuron in the hidden layer. 

Combining multi-scale sparse autoencoders to extract signal features from different time or frequency scales, in order to better capture the diversity of modulated signals. In addition, combining sparse autoencoders with other feature extraction methods such as Transformer and GNN to form a hybrid model enhances feature expression ability. Introducing structured regularization, such as group regularization or sparse group regularization, can better utilize the structured characteristics of signals, such as time-frequency characteristics. Furthermore, by sharing the feature extraction layer of sparse autoencoders and learning multiple related tasks like parameter estimation and channel modeling simultaneously, it can help improve the generalization ability of deep learning models. 

# _4.2. Implicit regularization_ 

Implicit regularization methods mainly include data augmentation techniques, which involve a series of transformations and expansions on training data to increase data diversity. By expanding the input space, data augmentation helps to improve the model’s adaptability to data in different communication scenarios and channel conditions. The DL model can better learn the invariance and generalization capability on unseen data when exposed to more different transformed signal samples during the training process. Zheng et al. [100] proposed a two-level data augmentation method based on spectral interference in DL. Firstly, the original signal is transformed into the frequency domain using the short-time FT. By using a bidirectional noise mask that satisfies the specific distribution, spectrum with the interference can be achieved. Finally, the augmented signal is reconstructed using the inverse FT. Tang et al. [101] proposed an intelligent method to programmatic data augmentation using auxiliary classifiers generate adversarial networks (ACGAN). Moreover, some training techniques are incorporated to avoid optimization problems in ACGAN, such as discriminator overfitting, generator divergence, and mode collapse. In [102], a hybrid data augmentation scheme is proposed to compensate for the AMC accuracy loss of lightweight network model structures. Hao et al. [103] proposed a new data augmentation scheme based on probability density function (PDF) and a method to determine the minimum sampling size required for data augmentation. Experimental results show that effective recognition can be achieved using approximately 60 % of the total samples in the Rayleigh channel. In addition, the proposed scheme can expand the training data under frequency and phase offset. 

Specifically, the contrastive learning [113] learns discriminative features by maximizing the similarity between positive sample pairs and minimizing the similarity between negative sample pairs. The input signal _x_ is subjected to two different data augmentation methods (such 

12 

> _X. Tian et al.                                                                                                                                                                                                                                     Signal Processing 242 (2026) 110444_ 

as adding noise, time-frequency transformation) to generate positive sample pairs ( _x_ 1, _x_ 2), and negative samples _x_ neg are randomly sampled from other signals. The model _fθ_ is trained to bring the representations of positive sample pairs closer together while pushing the representations of negative sample pairs further apart. The loss function can be written as 



where _s_ (⋅,⋅) represents the similarity function, such as the cosine similarity. _τ_ is a hyper-parameter used to control the sharpness of the distribution. 



where CE(⋅) represents the cross entropy function and Order(⋅) is the sequential label of the original fragment. 

# **5. Performance comparison** 

In this section, we first report on the publicly available AMC datasets and some specific simulation datasets in the AMC field Then we analyze the performance of a series of DL enabled AMC methods, including experimental conditions, AMC accuracy, and inference speed. We hope to summarize the severe challenges and key research directions faced by various types of modulation classification methods through analyzing experimental results on different conditions. 

# _5.1. Experimental dataset_ 

Currently, four publicly available datasets are popular for evaluating AMC performance of various methods, including RadioML 2016.04C [104], RadioML 2016.10A [105], RadioML 2018.01A [106], and RDL 2021.12 [107]. The RadioML 2016.04C [104] is a variable-SNR dataset with moderate LO drift and light fading. It contains 8 digital and 3 analog modulation schemes, including {BPSK, QPSK, 8PSK, 16QAM, 64QAM, BFSK, CPFSK, 4PAM, AM-DSB, AM-SSB, WBFM}. A total of 220, 000 I/Q signals of length 2 × 128 are evenly distributed across 11 categories with SNR ranging from − 20 dB to 18 dB. The RadioML 2016.10A [105] is a cleaner and more normalized version of RadioML 2016.04C, including 11 candidate modulation schemes as {BPSK, QPSK, 8PSK, 16QAM, 64QAM, GFSK, CPFSK, 4PAM, AM-DSB, AM-SSB, WBFM}. The RadioML 2018.01A [106] contains a total of 2000,000 I/Q signals covering 24 candidate modulation schemes {OOK, 4ASK, 8ASK, BPSK, QPSK, 8PSK, 16PSK, 32PSK, 16APSK, 32APSK, 64APSK, 128APSK, 16QAM, 32QAM, 64QAM, 128QAM, 256QAM, 927 AM-SSB-WC, AM-SSB-SC, AM-DSB-WC, AM-DSB-SC, FM, GMSK, OQPSK} with a signal length of 2 × 1024. The SNR range is from − 20 to 30 dB in steps of 2 dB. Unlike the time variant multi-path fading and Gaussian white noise in RadioML datasets, RDL 2021.12 [107] adopts Rayleigh multi-path fading or Rician multi-path fading with Gaussian white noise mixed with Alpha-stable distributed noise. It has the same set of candidate modulations as RadioML 2016.10a. The signal length is also 2 × 1024, but the SNR range is reduced to − 20 dB to 20 dB. The total number of samples has changed to 231,000. 

In addition to evaluations on public datasets, some studies have also been validated on specialized simulation datasets. In [75], B-FM is considered to evaluate the effectiveness of Multi-scale CNN. CFRMC 

2022 [76] contains AM-SSB, AM-DSB, BPSK, QPSK, 8PSK, GFSK, CPFSK, 16QAM, 64QAM, PAM4, and B-FM. The Rician and Rayleigh channel fading data with a maximum Doppler shift of 5 Hz are collected in the simulation. In [80], the pulse repetition interval (PRI) modulation schemes with six ratios of spurious pulses are studied to test the effectiveness of Attention RNN. The characteristics of some commonly used public datasets are summarized in Table 1. In most studies, the additive Gaussian white noise (AWGN) is considered. In actual communication process, the distribution of noise is usually mixed and unstable. Therefore, future simulations and validations should consider more complex channel conditions. 

# _5.2. Performance comparison_ 

In order to comprehensively evaluate and analyze various types of DL methods, we report experimental conditions and AMC performance of a series of DL methods in Table 2. Most DL methods consider AWGN channel conditions, while few studies consider uncertain noise [49,80]. According to the experimental results, AMC methods driven by CNN structures perform better than RNN, Transformer, and GNN. When SNR exceeds a certain threshold, almost all DL models can achieve an AMC accuracy of over 90 % on various datasets. The Attention RNN [80] even achieved over 99 % accuracy in the PRI modulation classification task. BiLSTM [77] achieved an accuracy of 99.81 % in the classification of eight types of modulation schemes. Hybrid models typically perform best due to the complementary effects of various modules. Due to the influence of low SNRs, the average classification accuracy of DL method is around 60 %. If the actual communication environment is poor, the availability of DL methods still needs further research, which means that DL enable AMC methods still face challenges in practical wireless and cognitive communication. 

On the other hand, only a small amount of work reported on the inference speed of the DL model, including the 0.402 ms of SCNN [45], 2.09 ms of CDSCNN [72], and 0.131 ms of MCNet [73]. Some DL models with attention mechanisms typically require more inference time, such as MobileViT [83] with 7.6 ms and MobileRaT [84] with 12 ms per signal on RadioML 2016.10A. Besides, it is worth noting that some hybrid models like ConvLSTMAE [56] can also achieve efficient inference with an inference speed of 0.004 ms per signal by using the appropriate data representation. In fact, the inference efficiency of the model is crucial for the deployment of DL model and the development of next-generation receivers. Only when communication latency is met can AMC based cognitive radio technology be successfully applied. 

**Table 1** 

Commonly used public datasets for AMC. 

|Parameters|RadioML2016|RadioML2018|RML22|CSPB.<br>ML.2023|
|---|---|---|---|---|
|Symbol rate<br>offset (kHz)|0.1~0.4|0.1~0.4|0.1~0.4|0.1~0.6|
|Frequency offset<br>(kHz)|0~10<sup>–2</sup>|10<sup>–4</sup>~10<sup>–2</sup>|0~10<sup>–3</sup>|−0.2~0.2|
|Phase offset|0~10<sup>–2 </sup>× 2π|10<sup>–4</sup>~10<sup>–2 </sup>×<br>2π|0~10<sup>–2 </sup><br>×2π|−0.1~0.1×<br>2π|
|Synchronization<br>error|0~0.02|0~0.02|0~0.02|0~0.25|
|Sampling points|2× 128|2× 1024|2×128|2×128|
|SNR (dB)|−20:2:18|−20:2:30|−20:2:20|2~20|
|Noise type|AWGN|AWGN|AWGN|AWGN|
|Channel model|Rice+Raleigh|Rice+Raleigh|3GPP|Rice+Raleigh|
|Number of<br>modulation<br>schemes|11|24|11|9|
|Sample quantity|220k|2560k|460k|120k|



13 

_Signal Processing 242 (2026) 110444_ 

_X. Tian et al._ 

## **Table 2** 

AMC performance of various DL enabled methods. 

|DL methods|Modulation schemes|Channel|SNR (dB)|Accuracy ( %)|Speed (ms)|
|---|---|---|---|---|---|
|ResNet [43]|RadioML 2018.01A|AWGN|−20:2:30|_>_90 at 8 dB|-|
|Typical CNN [44]|HisarMod2019.1|AWGN|−20:2:18|_>_90 at 14 dB|-|
||RadioML 2016.10A|||_>_90 at 4 dB||
|SCNN [45]|RadioML 2016.10A|AWGN|−20:2:18|77.72|0.402|
|Complex CNN [46]|RadioML 2016.10A|AWGN|−20:2:18|_>_75 at 0 dB|-|
|CDSCNN [72]|RadioML 2016.10A|AWGN|−20:2:18|62.47|2.09|
||RadioML 2016.10B|||63.15|2.06|
|MCNet [73]|RadioML 2018.01A|AWGN|−20:2:30|_>_93 at 10 dB|0.131|
|Cascaded CNN [74]|BPSK, QPSK, 8PSK,<br>16QAM, 64QAM|AWGN|−8:2:14|_>_90 at 4 dB|-|
|Multi-scale CNN [75]|BPSK, QPSK, B-FM, 64QAM, PAM4, GFSK, CPFSK, AM-DSB, AM-SSB|AWGN|−5:1:10|97.33 at 10 dB|-|
|Typical LSTM [49]|BPSK, QPSK, 8PSK, 16QAM|Uncertain noises|0:2:20|_>_90 at 12 dB|-|
|SL-LSTM [50]|RadioML 2016.10A|AWGN|−20:2:18|_>_90 at 2 dB|-|
|BiLSTM [77]|2ASK, 4ASK, 2FSK, 4FSK, 8FSK, BPSK, 16QAM, 32QAM|-|−5:1:10|99.81|-|
|GRU Net [78]|RadioML 2016.10A|AWGN|−20:2:18|_>_85 at 0 dB|-|
|Two-layer GRU [79]|RadioML 2016.10A|AWGN|−20:2:18|_>_80 at 0 dB|-|
|Attention RNN [80]|PRI modulation schemes|6 ratios of spurious pulses|-|_>_99|-|
|AvgNet [47]|RadioML 2016.10A|AWGN|−20:2:18|62.93|-|
||RadioML 2016.10B|||64.58||
|GCN [48]|RadioML 2016.10A|AWGN|−20:2:18|_>_85 at 0 dB|-|
|QSGCNet [76]|CFRMC 2022|AWGN|−20:2:20|61.23|-|
|Transformer [53]|RadioML 2016.04C|AWGN|−20:2:18–|_>_80 at−2 dB|-|
||RadioML 2016.10A||20:2:18–20:2:30|_>_60 at−2 dB||
||RadioML 2016.10B|||_>_60 at 4 dB||
|MCformer [54]|RadioML 2016.10B|AWGN|−20:2:18|_>_90 at 0 dB|-|
|Spatial Transformer [81]|16QAM, 64QAM, OFDM|AWGN|−20:2:20|63.01|-|
|R-Transformer [82]|RadioML 2018.01A|AWGN|−20:2:30|62.0|-|
|MobileViT [83]|RadioML 2016.10A|AWGN|−20:2:18–|65.9|7.6|
||RadioML 2018.01A||20:2:30|62.3|1.3|
|MobileRaT [84]|RadioML 2016.10A|AWGN|−20:2:18|54.6|12|
|MSR Transformer|OOK, 4–16ASK, 2–16FSK, 2–16PSK, 8–64QAM|AWGN|−20:2:18|62.7|17.3|
|[85]||||||
|CNN-LSTM [55]|RadioML 2016.10A|AWGN|−20:2:18|_>_90 at 6 dB|-|
|ConvLSTMAE [56]|RadioML 2016.10A|AWGN|−20:2:18|_>_90 at 0 dB|0.004|
|LSTM-AE [86]|RadioML 2016.10A|AWGN|−20:2:18|61.72|-|
|GrrNet [87]|BPSK, QPSK, 8PSK, 16QAM, 64QAM|AWGN|−5:2:15|_>_90 at 5 dB|-|
|Incept-LSTM [88]|RadioML 2018.01A|AWGN|−20:2:30|_>_70 at 4 dB|-|
|CTGNet [89]|RadioML 2016.10A|AWGN|−20:2:18|62.07|-|
||RadioML 2016.10B|||64.33||
|SB-IB CNN [90]|RadioML 2018.01A|AWGN|−20:2:30|_>_90 at 6 dB|0.594|
|Capsule Network [51]|2ASK, 2FSK, 4FSK, BPSK, QPSK, 16QAM, 64QAM, MSK|AWGN|0:1:15|_>_80 at 9 dB|-|
|CapsNet [52]|RadioML 2016.04 C|AWGN|−20:2:18|_>_80 at 4 dB|-|



# _5.3. Impact of SNR_ 

To observe the impact of SNR on AMC performance, we statistically analyzed and plotted the AMC accuracy distribution box plots of DL enabled methods on RadioML 2016.10A at various SNRs, as shown in Fig. 8. In wireless communication process, noises may come from various factors, including electromagnetic interference, imperfect equipment, etc. The impact of SNR on the AMC accuracy is significant, especially at low SNRs. As the SNR increases, the AMC accuracy 

gradually improves. It can be observed that at SNR _<_ − 14 dB, all methods exhibit an AMC accuracy of about 10 %, indicating that DL models have not learned any knowledge and are in a randomly selected state since there are 11 candidate modulation schemes. Some filtering and signal preprocessing methods for noise reduction can be considered to help enhance DL’s ability to analyze signals. On the other hand, signals can be enhanced by increasing transmission power or optimizing transmission paths. As SNR increases, the AMC accuracy of different DL enabled methods begins to show changes. When SNR _>_ 0 dB, the AMC 



**Fig. 8.** Accuracy distribution of various DL methods under different SNRs. 

14 

> _X. Tian et al.                                                                                                                                                                                                                                     Signal Processing 242 (2026) 110444_ 

accuracy of all methods is above 80 %. When SNR _>_ 2 dB, some methods can achieve an accuracy of over 90 % with small oscillations. This means that the factors limiting AMC accuracy have shifted from SNR to other factors, such as symbol rate and signal length. 

# _5.4. User guide_ 

Choosing the optimal architecture requires a balance between accuracy, data availability, and computing resources. For edge devices with strict latency requirements and limited resources, lightweight models such as MCNet [73] or dedicated RNNs such as GRU Net [78] should be prioritized. When accuracy is paramount and computing resources are sufficient, Transformer excels at capturing long-range dependencies in time-domain signals using large datasets, while hybrid DL structures such as Transformer [153,154] and CNN-LSTM [55] have more advantages. In addition, the choice of DL structures also depends on the input data format. CNN is an ideal choice for processing visual representations such as constellation diagrams, while RNN and Transformer are more suitable for raw I/Q sequences. 

# **6. Discussion and outlook** 

In recent years, DL has achieved remarkable results in the field of AMC. By utilizing deep neural networks for automatic feature extraction and classification, DL models have achieved excellent AMC performance. This achievement provides important support for applications such as wireless communication [127], radar [128], drone [129], and intelligent IoT [130]. Firstly, DL models have demonstrated its high adaptability and robustness in effectively identifying various complex modulation schemes. Secondly, DL models can better adapt to changes in the channel environment and perform well generalization capability. In addition, compared with traditional ML methods, DL is able to automatically learn to extract discriminative features from radio signal without relying on domain knowledge and expert information, improving the applicability and effectiveness of the model. 

In the selection process of deep learning models, the core lies in systematically balancing key performance indicators based on actual constraints. In resource constrained IoT environments, computational efficiency and low latency are primary considerations, and compact CNNs or GRUs that have undergone structural sparsity processing are commonly used to address computing and storage bottlenecks [147]. In high-throughput scenarios such as military communication, the accuracy of models, robustness to complex channel distortions, and system security and interpretability are given higher priority, often relying on more complex model structures such as Transformers or hybrid architectures, and tend to adopt localized deployment [78,108,148,149,159]. Model selection is essentially a systematic decision-making process that seeks dynamic balance between multidimensional factors such as complexity, interpretability, performance, and resource consumption. 

However, there are still some deficiencies that need to be addressed. Generally, DL models have high requirements for radio signals, and in the absence of large-scale training data, the performance of the model may be limited. On the other hand, DL models usually perform poorly when dealing with rare or unknown modulation schemes due to a lack of sufficient samples for training. The design of DL model structure also lacks theoretical guidance. It is challenging to choose and design appropriate DL model structures when facing complex communication scenarios and diverse modulation schemes. Furthermore, the interpretability of DL models remains a challenge. It is hard to explain how the DL model performs AMC and the corresponding basis. Therefore, we summarized and raised the following questions to help inspire the successful application of DL in AMC: 

- Rare modulation classification: How to use limited data to train accurate and reliable DL models, especially for rare or unknown modulation patterns? 

- Data augmentation technique: How to expand the diversity of training set through data augmentation technique to improve the generalization ability and robustness to noises of DL models? 

- Adaptability to channel conditions: How to make DL models better adapt to changes in channel environments, to accurately identify modulation schemes under different SNRs, multipath fading, and other conditions? 

- Model interpretability: How to explain and understand the decisionmaking process of DL models in AMC, making them more interpretable and credible? 

- Fusion method: How to combine traditional AMC methods with DL models to fully leverage their respective advantages and improve classification performance? 

- Efficient computing ability: How to design lightweight DL models to achieve efficient AMC on resource limited edge devices and meet the needs of real-time applications? 

- Multi-task learning and joint learning: How to use DL models for multi-task learning, while performing AMC and other related tasks like parameter estimation and channel modelling, to improve overall performance? 

- Transfer learning and zero-shot learning: How to develop transfer learning and zero-shot learning techniques to transfer learned knowledge to new modulation schemes, improve the generalization ability and adaptability of DL models? 

As shown in Fig. 9, future research directions can focus on addressing the above issues. By introducing more data augmentation techniques and transfer learning tricks, the performance of DL models in small data and rare modulation classification can be improved. Researchers need to explore new methods for domain knowledge representation and feature extraction to improve the interpretability and robustness of DL models. Moreover, building hybrid models by combining the advantages of DL model and traditional methods is a worthwhile research direction. In summary, DL has made significant achievements in the field of AMC, but there are still challenges. Through further research, we can expect greater improvement in the performance and application of DL in AMC. 

# **7. Conclusion** 

This paper has surveyed the recent advancements in numerous DL enabled AMC methods from the perspective of signal representations, DL model structures, and regularization techniques. Five typical signal representations are first introduced. Then the commonly used DL structures including CNNs, RNNs, GNNs, Transformers, and hybrid models in the AMC field have been described in detail, and corresponding achievements and limitations have been analyzed. Moreover, explicit and implicit regularization techniques for improving DL generalization ability have also been presented. Then we report the commonly used public and simulation datasets, and experimental results of various DL enabled AMC methods. In terms of AMC accuracy, most DL enabled methods exhibit over 90 % and 95 % when SNR _>_ 10 dB with the signal length of 2 × 128 and 2 × 1024, respectively. As for the inference speed, most DL enabled methods can achieve efficient inference with the support of GPU. Some lightweight DL models show realtime performance on edge computing devices. Finally, we summarize the limitations and challenges, and looked forward to key development directions. 

At present, the key development directions of DL for AMC are not limited to the research of DL models themselves, but also needs to consider deployment and application challenges in practical wireless communication scenarios. For example, continuous learning of DL models is a key solution to cope with constantly changing wireless communication scenarios. The development of large DL models is one of the effective ways to improve the generalization ability of DL. In the future, the joint application of multiple technologies is a feasible path to solve AMC problems. 

15 

> _X. Tian et al.                                                                                                                                                                                                                                     Signal Processing 242 (2026) 110444_ 



<!-- Start of picture text -->
AMC methods<br>Challenges<br>Rare modulation Complex channel Model Non-Gaussian Data fusion Inference Generalization<br>classification condition interpretability noises method efficiency capability<br>Directions<br>Zero-shot Multi-task Dimensionality Regularization Lightweight Transfer<br>Joint learning<br>learning learning reduction technique model learning<br><!-- End of picture text -->

**Application fields** : Radar, satellite, radio, mobile communication, IoT, electronic reconnaissance, spectrum monitoring, network optimization, etc. 

**Fig. 9.** Key future research directions of DL for AMC. 

# **CRediT authorship contribution statement** 

**Xinyu Tian:** Writing – original draft, Methodology, Formal analysis, Conceptualization. **Qinghe Zheng:** Writing – review & editing, Investigation, Funding acquisition, Formal analysis, Conceptualization. **Binglin Li:** Writing – original draft, Investigation. **Dali Qiao:** Writing – original draft, Methodology, Investigation. **Kan Yu:** Writing – review & editing, Investigation, Conceptualization. **Zhiqing Wei:** Visualization, Methodology, Investigation. **Bin Li:** Writing – review & editing, Visualization, Validation. **Hao Jiang:** Writing – review & editing, Investigation, Formal analysis, Conceptualization. **Xingwang Li:** Writing – review & editing, Resources, Methodology, Investigation. **Yun Lin:** Writing – review & editing, Investigation, Formal analysis, Data curation. **Guan Gui:** Writing – review & editing, Supervision. 

# **Declaration of competing interest** 

The authors declare that they have no conflict of interest. 

# **Funding Statement** 

This paper is supported by Shandong Provincial Natural Science Foundation under Grant No. ZR2023QF125, and Program for Young Innovative Research Team in Higher Education of Shandong Province under Grant No. 2024KJH005. 

# **Data availability** 

Data will be made available on request. 

# **References** 

- [1] O.A. Dobre, A. Abdi, Y. Bar-Ness, et al., Survey of automatic modulation classification techniques: classical approaches and new trends, IET Commun. 1 (2) (2007) 137–156. 

- [2] F. Zhang, C. Luo, J. Xu, et al., Deep learning based automatic modulation recognition: models, datasets, and challenges, Digit. Signal. Process. 129 (2022) 103650. 

- [3] Q. Zheng, P. Zhao, D. Zhang, et al., MR-DCAE: manifold regularization-based deep convolutional autoencoder for unauthorized broadcasting identification, Int. J. Intell. Syst. 36 (12) (2021) 7204–7238. 

- [4] C.X. Wang, X. You, X. Gao, et al., On the road to 6G: visions, requirements, key technologies and testbeds, IEEE Commun. Surv. Tutor. 25 (2) (2023) 905–974. 

- [5] Y. Wang, J. Wang, V.W.S. Wong, et al., Effective throughput maximization of NOMA with practical modulations, IEEE J. Select. Areas Commun. 40 (4) (2022) 1084–1100. 

- [6] A.P. Hermawan, R.R. Ginanjar, D. Kim, et al., CNN-based automatic modulation classification for beyond 5G communications, IEEE Commun. Lett. 24 (5) (2020) 1038–1041. 

- [7] Y. He, H. Wu, Q. Zheng, et al., A blind modulation classification method based on decision tree and high order cumulants, in, In. Conf. Appl. Electron. Pervad. Indust., Environ. Soc. (ApplePies) (2022) 312–319. 

[8] S. Zheng, S. Chen, P. Qi, et al., Spectrum sensing based on deep learning classification for cognitive radios, China Commun. 17 (2) (2020) 138–148. 

- [9] Q. Zheng, X. Tian, M. Yang, et al., PAC-Bayesian framework based drop-path method for 2D discriminative convolutional network pruning, Multidimens. Syst. Signal. Process. 31 (3) (2020) 793–827. 

- [10] X. Tian, Q. Zheng, Z. Yu, et al., A real-time vehicle speed prediction method based on a lightweight informer driven by big temporal data, Big. Data Cogn. Comput. 7 (3) (2023) 131. 

- [11] Y.F. Cheng, J. Feng, C. Liao, et al., Analysis and design of wideband low-RCS wide-scan phased array with AMC ground, IEEe Antennas. Wirel. Propag. Lett. 20 (2) (2020) 209–213. 

- [12] Q. Zheng, X. Tian, Z. Yu, et al., Application of wavelet-packet transform driven deep learning method in PM2.5 concentration prediction: a case study of Qingdao, China, Sustain. Cities. Soc. 92 (2023) 104486. 

- [13] P. Qi, T. Jiang, L. Wang, et al., Detection tolerant black-box adversarial attack against automatic modulation classification with deep learning, IEEe Trans. Reliab. 71 (2) (2022) 674–686. 

- [14] Q. Zheng, R. Wang, X. Tian, et al., A real-time transformer discharge pattern recognition method based on CNN-LSTM driven by few-shot learning, Electric Power Syst. Res. 219 (2023) 109241. 

- [15] J. Bagga, N. Tripathi, Study and comparison of various modulation classification techniques under noisy channel conditions, Int. J. Emerg. Technol. Adv. Eng. 2 (4) (2012) 216–221. 

- [16] Q. Zheng, X. Tian, N. Jiang, et al., Layer-wise learning based stochastic gradient descent method for the optimization of deep convolutional neural network, Journal of Intelligent & Fuzzy Systems 37 (4) (2019) 5641–5654. 

- [17] J. Shi, S. Hong, C. Cai, et al., Deep learning-based automatic modulation recognition method in the presence of phase offset, IEEe Access. 8 (2020) 42841–42847. 

- [18] A.K. Pathy, A. Kumar, R. Gupta, et al., Design and implementation of blind modulation classification for asynchronous MIMO-OFDM system, IEEe Trans. Instrum. Meas. 70 (2021) 1–11. 

[19] J. Huang, S. Huang, Y. Zeng, et al., Hierarchical digital modulation classification using cascaded convolutional neural network, J. Commun. Inform. Netw. 6 (1) (2021) 72–81. 

[20] S. Peng, S. Sun, Y.D Yao, A survey of modulation classification using deep learning: signal representation and data preprocessing, IEEe Trans. Neural Netw. Learn. Syst. 33 (12) (2021) 7020–7038. 

- [21] M.A. Abdel-Moneim, R.M. Al-Makhlasawy, N. Abdel-Salam Bauomy, et al., An efficient modulation classification method using signal constellation diagrams with convolutional neural networks, Gabor filtering, and thresholding, Trans. Emerg. Telecommun. Technol. 33 (5) (2022) e4459. 

- [22] P. Qi, X. Zhou, S. Zheng, et al., Automatic modulation classification based on deep residual networks with multimodal information, IEEe Trans. Cogn. Commun. Netw. 7 (1) (2020) 21–33. 

- [23] X. Wu, L. Lu, M. Jiang, Deep learning aided cyclostationary feature analysis for blind modulation recognition in massive MIMO systems, Digit. Signal. Process. 134 (2023) 103890. 

- [24] H.A. Hamed, A.K. Abdullah, S.B. Sadkhan, et al., M-ary quadrature amplitude modulation classification using skewness and kurtosis, in: 1st Babylon International Conference on Information Technology and Science (BICITS), 2021, pp. 109–112. 

- [25] A. Samarkandi, A. Almarhabi, H. Alhazmi, et al., Modulation classification in a multipath fading channel using deep learning: 16QAM, 32QAM and 64QAM, in: 30th Wireless and Optical Communications Conference (WOCC), 2021, pp. 6–10. 

- [26] W. Su, J.L. Xu, M. Zhou, Real-time modulation classification based on maximum likelihood, IEEE Commun. Lett. 12 (11) (2008) 801–803. 

- [27] B.F. Beidas, C.L. Weber, Higher-order correlation-based approach to modulation classification of digitally frequency-modulated signals, IEEE J. Select. Areas Commun. 13 (1) (1995) 89–101. 

- [28] C.Y. Huan, A. Polydoros, Likelihood methods for MPSK modulation classification, IEEE Trans. Commun. 43 (2/3/4) (1995) 1493–1504. 

16 

_Signal Processing 242 (2026) 110444_ 

- [29] O. Ozdemir, R. Li, P.K Varshney, Hybrid maximum likelihood modulation classification using multiple radios, IEEE Commun. Lett. 17 (10) (2013) 1889–1892. 

- [30] H.C. Wu, M. Saquib, Z. Yun, Novel automatic modulation classification using cumulant features for communications via multipath channels, IEEe Trans. Wirel. Commun. 7 (8) (2008) 3098–3105. 

- [31] X. Yan, G. Feng, H.C. Wu, et al., Innovative robust modulation classification using graph-based cyclic-spectrum analysis, IEEE Commun. Lett. 21 (1) (2016) 16–19. 

- [32] T. Chen, S. Gao, S. Zheng, et al., EMD and VMD empowered deep learning for radio modulation recognition, IEEe Trans. Cogn. Commun. Netw. 9 (1) (2022) 43–57. 

- [33] J.P. Kauppi, K. Martikainen, U. Ruotsalainen, Hierarchical classification of dynamically varying radar pulse repetition interval modulation patterns, Neural Netw. 23 (10) (2010) 1226–1237. 

- [34] A. Sengur, Multiclass least-squares support vector machines for analog modulation classification, Expert. Syst. Appl. 36 (3) (2009) 6681–6685. 

- [35] J. Chai, X. Chen, Y. Zhao, et al., Joint symbol rate-modulation format identification and OSNR estimation using random forest based ensemble learning for intermediate nodes, IEEe Photonics. J. 13 (6) (2021) 1–6. 

- [36] S. Luan, Y. Gao, W. Chen, et al., Automatic modulation classification: decision tree based on error entropy and global-local feature-coupling network under mixed noise and fading channels, IEEe Wirel. Commun. Lett. 11 (8) (2022) 1703–1707. 

- [37] S.A. Ghauri, I.M. Qureshi, A.N Malik, A novel approach for automatic modulation classification via hidden Markov models and Gabor features, Wirel. Pers. Commun. 96 (2017) 4199–4216. 

- [38] T.C. Clancy, A. Khawar, T.R Newman, Robust signal classification using unsupervised learning, IEEe Trans. Wirel. Commun. 10 (4) (2011) 1289–1299. 

- [39] A. Ali, F. Yangyu, Unsupervised feature learning and automatic modulation classification using deep learning model, Phys. Commun. 25 (2017) 75–84. 

- [40] K. Bu, Y. He, X. Jiang, et al., Adversarial transfer learning for deep learning based automatic modulation classification, IEEe Signal. Process. Lett. 27 (2020) 880–884. 

- [41] C. Zhang, Y. Xu, J. Yang, et al., Automatic modulation classification based on AlexNet with data augmentation, The J. China Univ. Posts Telecommun. 29 (5) (2022) 51. 

- [42] Y. Sun, E.A. Ball, Automatic modulation classification using techniques from image classification, IET Commun. 16 (11) (2022) 1303–1314. 

- [43] H. Zhang, L. Yuan, G. Wu, et al., Automatic modulation classification using involution enabled residual networks, IEEe Wirel. Commun. Lett. 10 (11) (2021) 2417–2420. 

- [44] K. Tekbıyık, A.R. Ekti, A. Gorçin, et al., Robust and fast automatic modulation ¨ classification with CNN under multipath fading channels, in: IEEE 91st Vehicular Technology Conference (VTC), 2020, pp. 1–6. 

- [45] H. Zhang, M. Huang, J. Yang, et al., A data preprocessing method for automatic modulation classification based on CNN, IEEE Commun. Lett. 25 (4) (2020) 1206–1210. 

- [46] Y. Tu, Y. Lin, C. Hou, et al., Complex-valued networks for automatic modulation classification, IEEe Trans. Veh. Technol. 69 (9) (2020) 10085–10089. 

- [47] Q. Xuan, J. Zhou, K. Qiu, et al., AvgNet: adaptive visibility graph neural network and its application in modulation classification, IEEe Trans. Netw. Sci. Eng. 9 (3) (2022) 1516–1526. 

- [48] K. Tonchev, N. Neshov, A. Ivanov, et al., Automatic modulation classification using graph convolutional neural networks for time-frequency representation, in: 25th IEEE International Symposium on Wireless Personal Multimedia Communications (WPMC), 2022, pp. 75–79. 

- [49] S. Hu, Y. Pei, P.P. Liang, et al., Robust modulation classification under uncertain noise condition using recurrent neural network, in: IEEE global communications conference (GLOBECOM), 2018, pp. 1–7. 

- [50] Y. Chen, W. Shao, J. Liu, et al., Automatic modulation classification scheme based on LSTM with random erasing and attention mechanism, IEEe Access. 8 (2020) 154290–154300. 

- [51] S. Zhou, Z. Wu, Z. Yin, et al., Blind modulation classification for overlapped cochannel signals using capsule networks, IEEE Commun. Lett. 23 (10) (2019) 1849–1852. 

- [52] L. Li, J. Huang, Q. Cheng, et al., Automatic modulation recognition: a few-shot learning method based on the capsule network, IEEe Wirel. Commun. Lett. 10 (3) (2020) 474–477. 

- [53] J. Cai, F. Gan, X. Cao, et al., Signal modulation classification based on the transformer network, IEEe Trans. Cogn. Commun. Netw. 8 (3) (2022) 1348–1357. 

- [54] S. Hamidi-Rad, S. Jain, Mcformer: a transformer based deep neural network for automatic modulation classification, in: IEEE Global Communications Conference (GLOBECOM), 2021, pp. 1–6. 

- [55] Z. Zhang, H. Luo, C. Wang, et al., Automatic modulation classification using CNNLSTM based dual-stream structure, IEEe Trans. Veh. Technol. 69 (11) (2020) 13521–13531. 

- [56] Y. Shi, H. Xu, L. Jiang, et al., ConvLSTMAE: a spatiotemporal parallel autoencoders for automatic modulation classification, IEEE Commun. Lett. 26 (8) (2022) 1804–1808. 

- [57] J. Li, M. Yang, Y. Liu, et al., Dynamic hand gesture recognition using multidirection 3D convolutional neural networks, Eng. Lett. 27 (3) (2019) 490–500. 

- [58] Q. Zheng, M. Yang, Q. Zhang, et al., A bilinear multi-scale convolutional neural network for fine-grained object classification, IAENG. Int. J. Comput. Sci. 45 (2) (2018) 340–352. 

- [59] Q. Zheng, X. Tian, M. Yang, et al., CLMIP: cross-layer manifold invariance based pruning method of deep convolutional neural network for real-time road type recognition, Multidimens. Syst. Signal. Process. 32 (1) (2021) 239–262. 

- [60] F.M. Caceres, K. Sithamparanathan, S. Sun, Theoretical analysis of hybrid SIC success probability under Rayleigh channel for uplink CR-NOMA, IEEe Trans. Veh. Technol. 71 (10) (2022) 10584–10599. 

- [61] X. Li, J. Zhang, Z. Wang, et al., Cell-free massive MIMO with multi-antenna users over Weichselberger Rician channels, IEEe Trans. Veh. Technol. 71 (11) (2022) 12368–12373. 

- [62] R. Gupta, S. Kumar, S. Majhi, Blind modulation classification for asynchronous OFDM systems over unknown signal parameters and channel statistics, IEEe Trans. Veh. Technol. 69 (5) (2020) 5281–5292. 

- [63] L. Zhang, C. Lin, W. Yan, et al., Real-time OFDM signal modulation classification based on deep learning and software-defined radio, IEEE Commun. Lett. 25 (9) (2021) 2988–2992. 

- [64] J. Zheng, Y. Lv, Likelihood-based automatic modulation classification in OFDM with index modulation, IEEe Trans. Veh. Technol. 67 (9) (2018) 8192–8204. 

- [65] F. Hameed, O.A. Dobre, D.C. Popescu, On the likelihood-based approach to modulation classification, IEEe Trans. Wirel. Commun. 8 (12) (2009) 5884–5892. 

- [66] A. Ramezani, I.M. Kim, D.I. Kim, et al., Likelihood-based modulation classification for multiple-antenna receiver, IEEE Trans. Commun. 61 (9) (2013) 3816–3829. 

- [67] M. Marey, O.A. Dobre, Blind modulation classification algorithm for single and multiple-antenna systems over frequency-selective channels, IEEe Signal. Process. Lett. 21 (9) (2014) 1098–1102. 

- [68] M.W. Aslam, Z. Zhu, A.K Nandi, Automatic modulation classification using combination of genetic programming and KNN, IEEe Trans. Wirel. Commun. 11 (8) (2012) 2742–2750. 

- [69] X. Fu, G. Gui, Y. Wang, et al., Automatic modulation classification based on decentralized learning and ensemble learning, IEEe Trans. Veh. Technol. 71 (7) (2022) 7942–7946. 

- [70] Z. Gao, Z. Zhu, A.K Nandi, Modulation classification in MIMO systems with distribution test ensemble, IEEe Access. 8 (2020) 128819–128829. 

- [71] T. Liu, Y. Guan, Y. Lin, Research on modulation recognition with ensemble learning, EURASIP. J. Wirel. Commun. Netw. 179 (2017) 1–10. 

- [72] C. Xiao, S. Yang, Z. Feng, Complex-valued depth-wise separable convolutional neural network for automatic modulation classification, IEEe Trans. Instrum. Meas. 72 (2023) 2522310. 

- [73] T. Huynh-The, C.H. Hua, Q.V. Pham, et al., MCNet: an efficient CNN architecture for robust automatic modulation classification, IEEE Commun. Lett. 24 (4) (2020) 811–815. 

- [74] J. Huang, S. Huang, Y. Zeng, et al., Hierarchical digital modulation classification using cascaded convolutional neural network, J. Commun. Inform. Netw. 6 (1) (2021) 72–81. 

- [75] R.R. Yakkati, R.R. Yakkati, R.K. Tripathy, et al., Radio frequency spectrum sensing by automatic modulation classification in cognitive radio system using multiscale deep CNN, IEEe Sens. J. 22 (1) (2021) 926–938. 

- [76] H. Bai, J. Yang, M. Huang, et al., A symmetric adaptive visibility graph classification method of orthogonal signals for automatic modulation classification, IET Communications 17 (10) (2023) 1208–1219. 

- [77] M.A. Hamza, S.B. Hassine, S. Larabi-Marie-Sainte, et al., Optimal bidirectional LSTM for modulation signal classification in communication systems, CMCComput. Mater. Contin 72 (2022) 3055–3071. 

- [78] R. Utrilla, E. Fonseca, A. Araujo, et al., Gated recurrent unit neural networks for automatic modulation classification with resource-constrained end-devices, IEEe Access. 8 (2020) 112783–112794. 

- [79] D. Hong, Z. Zhang, X. Xu, Automatic modulation classification using recurrent neural networks, in: 3rd IEEE International Conference on Computer and Communications (ICCC), 2017, pp. 695–700. 

- [80] X. Li, Z. Liu, Z. Huang, Attention-based radar PRI modulation recognition with recurrent neural networks, IEEe Access. 8 (2020) 57426–57436. 

- [81] M. Mirmohammadsadeghi, S.S. Hanna, D. Cabric, Modulation classification using convolutional neural networks and spatial transformer networks, in: 51st IEEE Asilomar Conference on Signals, Systems, and Computers, 2017, pp. 936–939. 

- [82] X. Liu, Automatic modulation classification based on improved R-Transformer, Int. Wireless Commun. Mob. Comput. (IWCMC) (2021) 1–8. 

- [83] Q. Zheng, S. Saponara, X. Tian, et al., A real-time constellation image classification method of wireless communication signals based on the lightweight network MobileViT, Cogn. Neurodyn. (2023) 1–13. 

- [84] Q. Zheng, X. Tian, Z. Yu, et al., MobileRaT: a lightweight radio transformer method for automatic modulation classification in drone communication systems, Drones 7 (10) (2023) 596. 

- [85] Q. Zheng, P. Zhao, H. Wang, et al., Fine-grained modulation classification using multi-scale radio transformer with dual-channel representation, IEEE Commun. Lett. 26 (6) (2022) 1298–1302. 

- [86] Z. Ke, H. Vikalo, Real-time radio technology and modulation classification via an LSTM auto-encoder, IEEe Trans. Wirel. Commun. 21 (1) (2021) 370–382. 

- [87] S. Huang, R. Dai, J. Huang, et al., Automatic modulation classification using gated recurrent residual network, IEEe Internet. Things. J. 7 (8) (2020) 7795–7807. 

- [88] Q. Zhou, X. Jing, Y. He, et al., LSTM-based automatic modulation classification, in: IEEE International Symposium on Broadband Multimedia Systems and Broadcasting (BMSB), 2020, pp. 1–4. 

- [89] D. Wang, M. Lin, X. Zhang, et al., Automatic modulation classification based on CNN-Transformer graph neural network, Sensors 23 (16) (2023) 7281. 

17 

_Signal Processing 242 (2026) 110444_ 

_X. Tian et al._ 

[90] S.H. Kim, C.B. Moon, J.W. Kim, et al., A hybrid deep learning model for automatic modulation classification, IEEe Wirel. Commun. Lett. 11 (2) (2021) 313–317. 

- [91] M.A. Abdel-Moneim, W. El-Shafai, N. Abdel-Salam, et al., A survey of traditional and advanced automatic modulation classification techniques, challenges, and some novel trends, Int. J. Commun. Syst. 34 (10) (2021) e4762. 

- [92] S. Chang, S. Huang, R. Zhang, et al., Multitask-learning-based deep neural network for automatic modulation classification, IEEe Internet. Things. J. 9 (3) (2021) 2192–2206. 

- [93] R.R. Yakkati, R.R. Yakkati, R.K. Tripathy, et al., Radio frequency spectrum sensing by automatic modulation classification in cognitive radio system using multiscale deep CNN, IEEe Sens. J. 22 (1) (2021) 926–938. 

- [94] S. Peng, H. Jiang, H. Wang, et al., Modulation classification based on signal constellation diagrams and deep learning, IEEe Trans. Neural Netw. Learn. Syst. 30 (3) (2018) 718–727. 

- [95] Y. Kumar, M. Sheoran, G. Jajoo, et al., Automatic modulation classification based on constellation density using deep learning, IEEE Commun. Lett. 24 (6) (2020) 1275–1278. 

- [96] Q. Zheng, X. Tian, Z. Yu, et al., DL-PR: generalized automatic modulation classification method based on deep learning with priori regularization, Eng. Appl. Artif. Intell. 122 (2023) 106082. 

- [97] F. Wang, Y. Zhou, H. Yan, et al., Enhancing the generalization ability of deep learning model for radio signal modulation recognition, Appl. Intell. 53 (2023) 18758–18774. 

- [98] Y. Wang, G. Gui, T. Ohtsuki, et al., Multi-task learning for generalized automatic modulation classification under non-Gaussian noise with varying SNR conditions, IEEe Trans. Wirel. Commun. 20 (6) (2021) 3587–3596. 

- [99] X. Zeng, Y. Liu, A multiple representation network with adversarial regularization for automatic modulation recognition, in: IEEE 20th International Conference on Communication Technology (ICCT), 2020, pp. 213–217. 

- [100] Q. Zheng, P. Zhao, Y. Li, et al., Spectrum interference-based two-level data augmentation method in deep learning for automatic modulation classification, Neural Comput. Appl. 33 (13) (2021) 7723–7745. 

- [101] B. Tang, Y. Tu, Z. Zhang, et al., Digital signal modulation classification with data augmentation using generative adversarial nets in cognitive radio networks, IEEe Access. 6 (2018) 15713–15722. 

- [102] F. Wang, T. Shang, C. Hu, et al., Automatic modulation classification using hybrid data augmentation and lightweight neural network, Sensors 23 (9) (2023) 4187. 

- [103] C. Hao, X. Dang, X. Yu, et al., Probability density function based data augmentation for deep neural network automatic modulation classification with limited training data, IET Commun. 17 (7) (2023) 852–862. 

- [104] H. Zhou, J. Bai, Y. Wang, et al., Few-shot electromagnetic signal classification: a data union augmentation method, Chinese J. Aeronaut. 35 (9) (2022) 49–57. 

- [105] T.J. O’shea, N. West, Radio machine learning dataset generation with GNU radio, in: 6th GNU Radio Conference, 2016, pp. 1–6. 

- [106] T.J. O’Shea, T. Roy, T.C Clancy, Over-the-air deep learning based radio signal 

   - classification, IEEe J. Sel. Top. Signal. Process. 12 (1) (2018) 168–179. 

- [107] S. Luan, Y. Gao, T. Liu, et al., Automatic modulation classification: cauchy-Scorefunction-based cyclic correlation spectrum and FC-MLP under mixed noise and fading channels, Digit. Signal. Process. 126 (2022) 103476. 

- [108] Y. Wang, G. Gui, H. Gacanin, et al., Federated learning for automatic modulation classification under class imbalance and varying noise condition, IEEE Trans. Cogn. Commun. Netw. 8 (1) (2021) 86–96. 

- [109] R. Khan, Q. Yang, I. Ullah, et al., 3D convolutional neural networks based automatic modulation classification in the presence of channel noise, IET Commun. 16 (5) (2022) 497–509. 

- [110] N. Srivastava, G. Hinton, A. Krizhevsky, et al., Dropout: a simple way to prevent neural networks from overfitting, J. Mach. Learn. Res. 15 (1) (2014) 1929–1958. 

- [111] Y. Choukroun, E. Kravchik, F. Yang, et al., Low-bit quantization of neural networks for efficient inference, in: IEEE/CVF International Conference on Computer Vision Workshop (ICCVW), 2019, pp. 3009–3018. 

- [112] A. Ali, Y. Fan, Automatic modulation classification using deep learning based on sparse autoencoders with nonnegativity constraints, IEEe Signal. Process. Lett. 24 (11) (2017) 1626–1630. 

- [113] C. Xiao, S. Yang, Z. Feng, L. Jiao, MCLHN: towards automatic modulation classification via masked contrastive learning with hard negatives, IEEe Trans. Wirel. Commun. 23 (10) (2024) 14304–14319. 

- [114] R. Li, S. Liu, G. Wang, et al., Jigsawgan: auxiliary learning for solving jigsaw puzzles with generative adversarial networks, IEEE Trans. Image Process. 31 (2021) 513–524. 

- [115] Q. Zheng, et al., Reconstruction error based implicit regularization method and its engineering application to lung cancer diagnosis, Eng. Appl. Artif. Intell. 139 (2025) 109439. 

- [116] Q. Zheng, et al., Robust automatic modulation classification using asymmetric trilinear attention net with noisy activation function, Eng. Appl. Artif. Intell. 141 (2025) 109861. 

- [117] M. Patel, X. Wang, S. Mao, Data augmentation with conditional GAN for automatic modulation classification, in: 2nd ACM Workshop on Wireless Security and Machine Learning, 2020, pp. 31–36. 

- [118] L. Yin, X. Xiang, Y. Liang, et al., Modulation classification with data augmentation based on a semi-supervised generative model, Wireless Netw. 30 (6) (2024) 5683–5696. 

- [119] E. Shtaiwi, A. El Ouadrhiri, M. Moradikia, et al., Mixture GAN for modulation classification resiliency against adversarial attacks, in: IEEE Global Communications Conference, 2022, pp. 1472–1477. 

- [120] P.F. Araujo-Filho, G. Kaddoum, M. Naili, et al., Multi-objective GAN-based adversarial attack technique for modulation classifiers, IEEE Commun. Lett. 26 (7) (2022) 1583–1587. 

- [121] J. Bai, X. Liu, Y. Wang, et al., Integrating prior knowledge and contrast feature for signal modulation classification, IEEe Internet. Things. J. 11 (12) (2024) 21461–21473. 

- [122] S. Zhang, Y. Lin, J. Yu, et al., HFAD: homomorphic filtering adversarial defense against adversarial attacks in automatic modulation classification, IEEe Trans. Cogn. Commun. Netw. 10 (3) (2024) 880–892. 

- [123] M. Khosravy, N. Gupta, N. Dey, et al., Underwater IoT network by blind MIMO OFDM transceiver based on probabilistic Stone’s blind source separation, ACM. Trans. Sens. Netw. 18 (3) (2022) 1–27. 

- [124] Y. Liu, Z. Tan, H. Hu, et al., Channel estimation for OFDM, IEEE Commun. Surv. Tutor. 16 (4) (2014) 1891–1908. 

- [125] L. Haring, Y. Chen, A. Czylwik, Automatic modulation classification methods for ¨ wireless OFDM systems in TDD mode, IEEE Trans. Commun. 58 (9) (2010) 2480–2485. 

- [126] A. Kumar, K.K. Srinivas, S. Majhi, Automatic modulation classification for adaptive OFDM systems using convolutional neural networks with residual learning, IEEe Access. 11 (2023) 61013–61024. 

- [127] H. Tan, Z. Zhang, Y. Li, et al., PASS-Net: a Pseudo classes and stochastic classifiers based network for few-shot class-incremental automatic modulation classification, IEEe Trans. Wirel. Commun. 23 (12) (2024) 17987–18003. 

- [128] X. Zhang, Y. Wang, H. Huang, et al., Few-shot automatic modulation classification using architecture search and knowledge transfer in radar-communication coexistence scenarios, IEEe Internet. Things. J. 11 (19) (2024) 32067–32078. 

- [129] H. Fei, B. Wang, H. Wang, et al., MobileAmcT: a lightweight mobile automatic modulation classification Transformer in drone communication systems, Drones 8 (8) (2024) 357. 

- [130] D. Sarkar, S. Yadav, R. Cenkeramaddi, et al., TDRA: transformer based deep recurrent architecture for automatic modulation classification (AMC) pertinent to intelligent reflecting surface assisted internet of things (IoT) networks, IEEe Internet. Things. J. 11 (23) (2024) 38907–38924. 

- [131] F. Meng, P. Chen, L. Wu, et al., Automatic modulation classification: a deep learning enabled approach, IEEe Trans. Veh. Technol. 67 (11) (2018) 10760–10772. 

- [132] J. Cao, R. Zhu, L. Wu, et al., Multi-feature fusion for enhanced feature representation in automatic modulation recognition, IEEe Access. 13 (2025) 1164–1178. 

- [133] A. Kumar, M.S. Chaudhari, S. Majhi, Automatic modulation classification for OFDM systems using bi-stream and attention-based CNN-LSTM model, IEEE Commun. Lett. 28 (3) (2024) 552–556. 

[134] L. Yao, F. Li, H. Zhang, et al., Modulation format recognition in a UVLC system based on an ultra-lightweight model with communication-informed knowledge distillation, Opt. Express. 32 (8) (2024) 13095–13110. 

- [135] Y. Chen, X. Dai, D. Chen, et al., Mobile-Former: bridging MobileNet and Transformer, in: Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 2022, pp. 5270–5279. 

- [136] B. Xu, U.A. Bhatti, H. Tang, et al., Towards explainability for AI-based edge wireless signal automatic modulation classification, J. Cloud Comput. 13 (1) (2024) 10. 

- [137] Z. Li, W. Zhang, Y. Wang, et al., A lightweight multi-feature fusion structure for automatic modulation classification, Phys. Commun. 61 (2023) 102170. 

- [138] S. Adams, M. Taylor, C. Crofford, et al., Exploring explainable AI techniques for radio frequency machine learning, in: IEEE International Conference on Machine Learning for Communication and Networking (ICMLCN), 2024, pp. 543–549. 

- [139] D. Slack, S. Hilgard, E. Jia, et al., Fooling lime and shap: adversarial attacks on post hoc explanation methods, in: Proceedings of the AAAI/ACM Conference on AI, Ethics, and Society, 2020, pp. 180–186. 

- [140] M. Zhang, J. Ma, Z. Zhang, et al., FedeAMR-CFF: a federated automatic modulation recognition method based on characteristic feature fine-tuning, Sensors 25 (13) (2025) 4000. 

[141] R. Zhang, S. Chang, Z. Wei, et al., Modulation classification of active attacks in Internet of Things: lightweight MCBLDN with spatial transformer network, IEEe Internet. Things. J. 9 (19) (2022) 19132–19146. 

[142] Z. Wu, X. Ma, F. Chang, et al., Enhanced sensing for automotive mmWave radar: super-resolution range and angle estimation with coherent extension and advanced IAA, IEEE Trans. Consum. Electron. 71 (2) (2025) 4797–4806. 

- [143] S.M. Patole, M. Torlak, D. Wang, et al., Automotive radars: a review of signal processing techniques, IEEe Signal. Process. Mag. 34 (2) (2017) 22–35. 

- [144] F. Engels, P. Heidenreich, M. Wintermantel, et al., Automotive radar signal processing: research directions and practical challenges, IEEe J. Sel. Top. Signal. Process. 15 (4) (2021) 865–878. 

- [145] Z.A. Kudyshev, D. Sychev, Z. Martin, et al., Machine learning assisted quantum super-resolution microscopy, Nat. Commun. 14 (1) (2023) 4828. 

- [146] A. Moussa, W. Liu, Y.D. Zhang, et al., Multi-target location and Doppler estimation in multistatic automotive radar applications, IEEE Tran. Radar Syst. 2 (2024) 215–225. 

- [147] J.A. Pruneski, R.J. Williams III, B.U. Nwachukwu, et al., The development and deployment of machine learning models, Knee Surg., Sports Traumatol., Arthroscopy 30 (12) (2022) 3917–3923. 

- [148] C.E. Mosquera-Trujillo, J.C. Lugo-Rojas, D.F. Collazos-Huertas, et al., Explainable deep kernel learning for interpretable automatic modulation classification, Computers 14 (9) (2025) 372. 

18 

> _X. Tian et al.                                                                                                                                                                                                                                     Signal Processing 242 (2026) 110444_ 

- [149] R. Zhang, Z. Yin, Z. Wu, et al., A novel automatic modulation classification method using attention mechanism and hybrid parallel neural network, Appl. Sci. 11 (3) (2021) 1327. 

- [150] S. Zheng, P. Qi, S. Chen, et al., Fusion methods for CNN-based automatic 

   - modulation classification, IEEe Access. 7 (2019) 66496–66504. 

- [151] T. Baltruaitis, C. Ahuja, L.P. Morency, Multimodal machine learning: a survey and taxonomy, IEEe Trans. Pattern. Anal. Mach. Intell. 41 (2) (2019) 423–443. 

- [152] H. Han, Z. Ren, L. Li, et al., Automatic modulation classification based on deep feature fusion for high noise level and large dynamic input, Sensors 21 (6) (2021) 2117. 

- [153] D. Sarkar, S.S. Yadav, L.R. Cenkeramaddi, et al., TDRA: transformer based deep recurrent architecture for automatic modulation classification (AMC) pertinent to intelligent reflecting surface assisted internet of things (IoT) networks, IEEe Internet. Things. J. 11 (23) (2024) 38907–38924. 

- [154] M. Gwak, J. Cha, H. Yoon, et al., Lightweight transformer model for mobile application classification, Sensors 24 (2) (2024) 564. 

- [155] M. Shao, D. Li, S. Hong, et al., IQFormer: a novel transformer-based model with multi-modality fusion for automatic modulation recognition, IEEe Trans. Cogn. Commun. Netw. 11 (3) (2024) 1623–1634. 

- [156] S. Ying, S. Huang, S. Chang, et al., A convolutional and transformer based deep neural network for automatic modulation classification, China Commun. 20 (5) (2023) 135–147. 

- [157] Y. Zhang, Z. Zhou, Y. Cao, et al., MAMC-Optimal on accuracy and efficiency for automatic modulation classification with extended signal length, IEEE Commun. Lett. 28 (12) (2024) 2864–2868. 

- [158] L. Huang, Y. Zhang, W. Pan, et al., Visualizing deep learning-based radio 

   - modulation classifier, IEEe Trans. Cogn. Commun. Netw. 7 (1) (2020) 47–58. 

- [159] R. Lin, W. Ren, X. Sun, et al., A hybrid neural network for fast automatic modulation classification, IEEe Access. 8 (2020) 130314–130322. 

- [160] L. Deng, G. Li, S. Han, et al., Model compression and hardware acceleration for neural networks: a comprehensive survey, Proc. IEEE 108 (4) (2020) 485–532. 

19 

