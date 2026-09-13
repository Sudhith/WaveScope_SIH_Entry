

### _Review_ 

# **Deep Learning for Automatic Modulation Classification: A Review** 

**AnuraagChandra Singh Thakur * and Masudul Imtiaz** 

Department of Electrical and Computer Engineering, Clarkson University, Potsdam, NY 13699, USA; mimtiaz@clarkson.edu 

***** Correspondence: anuthak@clarkson.edu 

### **Abstract** 

Automatic modulation classification (AMC) is a key component of spectrum awareness, cognitive radio, and signal intelligence, enabling receivers to identify modulation schemes from noisy in-phase and quadrature (IQ) observations. Traditional approaches rely on likelihoodbased methods or handcrafted feature extraction, which often struggle under channel impairments and real-world variability. Recent advances in deep learning enable models to learn directly from multiple signal representations, including raw IQ samples, engineered features, and time–frequency or constellation-based encodings, improving adaptability across diverse signal conditions. This paper presents a structured review of deep learning approaches for AMC, including CNNs, RNN/LSTM models, and transformer-based architectures, with a focus on performance, robustness, and system-level trade-offs. We analyze how representation choices, dataset design, and evaluation protocols influence reported results, and highlight key challenges such as domain shift, low-SNR environments, and multi-signal interference. Finally, we outline future directions focused on improving generalization, integrating classical signal processing with learning-based methods, and enabling efficient deployment in real-world and resource-constrained systems. 

**Keywords:** automatic modulation classification; convolutional neural networks; deep learning; RF machine learning; spectrum monitoring; transformers 

## **1. Introduction** 



Academic Editors: Mingqian Liu, Yunfei Chen, Huaji Zhou and Junlin Zhang 

Received: 4 April 2026 Revised: 11 May 2026 Accepted: 13 May 2026 Published: 18 May 2026 

**Copyright:** © 2026 by the authors. Licensee MDPI, Basel, Switzerland. This article is an open access article distributed under the terms and conditions of the Creative Commons Attribution (CC BY) license. 

Automatic modulation classification (AMC) focuses on identifying the modulation format directly from received signal observations, without relying on prior knowledge of the transmitter. Beyond the modulation label itself, operational systems often seek to infer higher-layer protocol characteristics (e.g., access schemes, coding, or adaptive-rate behavior), making AMC part of a broader “signal intelligence” pipeline. For example, low-power IoT systems such as LoRaWAN adapt parameters (e.g., spreading factor and data rate) to changing link budgets, so a monitoring receiver faces diverse waveforms and operating points even within a single deployment [1,2]. 

Similarly, spectrum monitoring sites and cognitive radios must operate under uncertain channels and non-stationary interference, motivating methods that scale beyond handcrafted feature extraction. 

Classical AMC approaches are typically categorized as likelihood-based or featurebased. Likelihood-based methods compare hypotheses under assumed signal and noise models, but can be computationally expensive and fragile to model mismatch [3,4]. One advantage of CNNs and transformer-based models is that they eliminate the need for 

_Electronics_ **2026** , _15_ , 2163 

https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

2 of 29 

manual feature extraction, which is often limited by the designer’s statistical tools and prior domain knowledge. Instead, these models learn hierarchical and task-relevant representations directly from raw data, enabling them to capture complex, nonlinear patterns that may be difficult to model explicitly. This data-driven approach allows for greater adaptability to diverse signal conditions, including varying SNRs, channel impairments, and modulation types, leveraging the power of automatic learning to discover complex patterns and relationships that may not be apparent through traditional, hand-engineered approaches. 

Feature-based methods compute descriptors (e.g., higher-order statistics, cyclostationary features) and then apply an AMC classifier. Broad surveys summarize these approaches and their limitations in non-ideal channels and at scale [5]. More recently, eye diagrams and constellation diagrams are also commonly used for modulation classification [6,7]. Deep learning (DL) methods, by contrast, can learn representations directly from data and have become a major direction in RF machine learning (RFML), particularly after the “convolutional radio” paradigm showed that compact CNNs can learn discriminative features from raw IQ samples [8,9]. As the field of DL has advanced, the range of tools used in AMC has expanded as well. These architectures—including CNNs, transformers, LSTMs, and RNNs—are examined in this review. 

Beyond modulation recognition, similar DL approaches have also been applied to detect Forward Error Correction (FEC) coding schemes in non-cooperative communication environments where the receiver has no prior knowledge of the transmitter configuration. For example, Ramabadran et al. proposed a method for blind recognition of LDPC code parameters under erroneous channel conditions by exploiting the structural properties of sparse parity-check matrices to infer coding parameters from noisy observations [10]. More recently, DL methods have been introduced to improve robustness in low signal-to-noise environments. Zhang and Zhang proposed a cascade neural network architecture that combines denoising and classification networks to automatically learn LDPC (Low-Density Parity Check) code features from received signals, improving blind recognition performance under noisy conditions [11]. It employs a transformer-based method to accomplish this. Similarly, CNNs have been applied to communication signal classification tasks due to their ability to learn spatial correlations in structured signal representations. 

A significant amount of literature exists on DL techniques for FEC detection in addition to AMC. The works discussed here are not exhaustive but rather provide a brief overview to illustrate representative approaches and current research trends. DL tools can be applied throughout the entire signal intelligence pipeline, from modulation and forward error correction (FEC) to protocol detection, making this an important area for research and awareness. Figure 1 illustrates the system-level AMC pipeline, from RF inputs to representation, model inference, training, and evaluation under realistic conditions. 



<!-- Start of picture text -->
RF Input Signal Representation Learning Models Deployment<br>(IQ samples, constel- Raw IQ, A– ϕ , CNN, LSTM, Edge devices,<br>lations, TF maps) Spectrograms transformer real-time systems<br>Data & Training Evaluation<br>Augmentation, syn- SNR variation, multi-<br>thetic + OTA data signal, domain shift<br><!-- End of picture text -->

**Figure 1.** System-level view of deep learning-based automatic modulation classification (AMC). The pipeline illustrates the progression from RF inputs to signal representations and model inference, along with training and evaluation under realistic conditions such as varying SNR, multi-signal environments, and domain shift. The system can be continuously retrained in a feedback loop, allowing the model to adapt and improve over time. 

Additionally, recent advances in deep learning have expanded across a range of radar sensing tasks, including multi-target detection, parameter estimation, and vehicle percep- 

https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

3 of 29 

tion. Recent work in radar perception highlights the limitations of traditional peak-based processing, which often reduces rich radar signals into sparse point clouds and struggles to separate targets from clutter. Deep learning-based approaches instead operate directly on image-like radar representations, preserving more information for improved object detection. These methods demonstrate that learning-based models can significantly enhance target discrimination and overall perception capability in automotive radar systems [12]. In addition, deep learning has been applied to real-time detection and classification of road users using frequency modulated continuous wave radar data. By leveraging architectures such as YOLO on range-Doppler-angle spectra, these approaches enable end-to-end detection in urban environments with competitive accuracy. Experimental evaluations show that such systems can achieve strong performance while maintaining real-time capability [13]. 

Other research addresses the challenge of detecting multiple targets under complex clutter conditions that deviate from standard Gaussian assumptions. Neural network-based solutions have been proposed to process raw radar signals and adapt to varying clutter distributions and noise levels without requiring explicit statistical modeling. These approaches consistently outperform traditional detectors in terms of the detection probability across diverse scenarios [14]. Further studies explore convolutional neural networks for directly estimating target parameters such as range and velocity from range-Doppler maps. By bypassing conventional multi-stage signal processing pipelines, these methods improve both estimation accuracy and computational efficiency. The results demonstrate robust performance across different noise regimes, reinforcing the effectiveness of deep learning for radar-based sensing and tracking [15]. 

Peng et al. introduce SIMAC, a semantic-driven framework that integrates sensing and communication through a shared multimodal representation. By leveraging semantic communication, the system transmits task-relevant information rather than raw data, improving efficiency while preserving critical features. Using multimodal inputs (e.g., radar) and multi-task learning, SIMAC jointly performs sensing and communication objectives, highlighting a shift toward more context-aware and task-oriented wireless systems relevant to RFML and AMC [16]. 

These developments highlight the growing role of data-driven approaches in a wide range of closely related signal processing and wireless sensing applications. Table 1 summarizes these RF inference tasks and representative approaches. 

In the following sections, we systematically examine the key components shaping deep learning-based AMC, including signal representations, model architectures, and evaluation methodologies. We begin by analyzing how different input representations and dataset design choices influence learning behavior and reported performance. We then review major model families—CNNs, sequence models, and transformer-based approaches—highlighting their strengths, limitations, and computational trade-offs. Finally, we discuss real-world challenges such as domain shift, low-SNR conditions, and multisignal environments. It is important to note that reported performance across studies is often difficult to compare directly, as results depend heavily on dataset selection, SNR ranges, preprocessing pipelines, and extensive hyperparameter tuning. As a result, this review emphasizes not only reported accuracy, but also the underlying assumptions and experimental conditions that shape these outcomes, providing a more grounded perspective on the current state of the field. 

https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

4 of 29 

**Table 1.** Extended RF inference tasks beyond modulation classification. 

|Modulation Classifcation|Identifying the modulation scheme (e.g., BPSK, QPSK, QAM)<br>from received signals; core task in AMC.|CNNs, LSTMs, transform-<br>ers [9,17,18]|
|---|---|---|
|FEC/Coding Scheme Recognition|Inferring forward error correction schemes (e.g., LDPC, convolu-<br>tional codes) from received data.|CNN and DL-based LDPC<br>recognition [10,11]|
|Interference Classifcation|Identifying types of interference (e.g., WiFi vs Bluetooth vs.<br>noise sources).|Semi-supervised CNNs [19]|
|Open-Set/Unknown Signal Detection|Detecting signals not seen during training and rejecting un-<br>known classes.|Domain generalization and<br>OTA evaluation [20,21]|
|Channel/Impairment Estimation|Estimating channel effects such as fading, frequency offset,<br>phase noise, and hardware distortions.|DL-based correction and<br>estimation [22,23]|
|Signal Detection/Spectrum Sensing|Determining the presence or absence of signals in a frequency<br>band under noise and interference.|DL-based spectrum monitor-<br>ing [24,25]|
|Multi-Signal/Emitter Separation|Identifying and separating overlapping signals from multiple<br>transmitters in time/frequency.|CNN-based and radar-signal<br>approaches [26,27]|
|Radio Access Technology (RAT) Identifcation|Detecting communication protocols (e.g., LTE, WiFi, LoRa)<br>using time–frequency or spectral patterns.|CNN on spectrograms [25,28]|
|Protocol Behavior/Adaptation Detection|Characterizing adaptive behaviors such as rate control, power<br>adjustment, or IoT link adaptation.|IoT and LoRa-based analy-<br>sis [1]|
|Device/Transmitter Identifcation<br>(RF Fingerprinting)|Identifying unique hardware signatures of transmitters based<br>on RF impairments.|DL-based RF fngerprint-<br>ing [29,30]|
|Radar Target Detection and Localization|Detecting, localizing, and tracking multiple targets in radar<br>scenes, including estimation of position, range, and velocity<br>under noise and clutter conditions.|DL-based multi-target detec-<br>tion and parameter estima-<br>tion [14,15,31]|
|Radar Object Classifcation and<br>Scene Understanding|Classifying and identifying objects (e.g., vehicles, pedestrians)<br>and performing scene-level perception using radar representa-<br>tions such as range–Doppler or range–angle maps.|CNNs and YOLO-based radar<br>perception [12,13]|



## **2. Review Strategy** 

This review synthesizes DL-based AMC research, with an emphasis on understanding these dependencies and clarifying where performance claims are effectively translated, or fail to be translated, to operational RF environments. The paper identifies key limitations of current RFML techniques as well as outlines promising directions for future research. In this paper, we survey five major areas of progress: 

1. Signal Representations and Dataset Design: Analysis of raw IQ data, engineered features, and time–frequency or constellation-based representations, along with the impact of dataset realism and evaluation protocols on reported performance. 

2. Convolutional Neural Networks (CNNs): CNN-based approaches for AMC, including baseline architectures, robustness enhancements, hybrid feature integrations, and lightweight models for deployment. 

3. Sequence Models (RNNs and LSTMs): Temporal modeling techniques that capture sequential dependencies in RF signals, with discussion of their strengths, limitations, and role relative to CNN-based methods. Figure 2 illustrates these signal representations, while Table 2 summarizes their advantages and limitations. 

4. Transformer-Based Architectures: Attention-driven models that enable global context learning from IQ sequences and derived representations, including design considerations and performance trade-offs. 

5. Real-World Challenges and System-Level Considerations: Challenges include domain shift, low-SNR environments, multi-signal interference, and deployment constraints, alongside methods such as transfer learning and ensemble learning to improve accuracy. 

https://doi.org/10.3390/electronics15102163 



<!-- Start of picture text -->
Raw IQ Sequences Engineered Features Image Encodings<br>Amplitude 10 Spectrogram Power(dB)<br>Extracted =a 8, Saal bad= 4 -20a<br>Features 2 4 7 = "ee . -60<br>F=] Phase @ : Mean amplitude ee -80<br>2 , K <a 0 -100<br>i > Bee + Mean phase 0 02 04 06 08 10<br>NG A ©: Standardof amplitude deviation Constellationi pillDiagram<br>Samples || Spectrum € “ Spectral entropy<br>K_: Spectral kurtosis<br>| (In-Phase) +++: Other statistics Eye Diagram<br>x —_ ) * ; \ > ab <a J<br><!-- End of picture text -->

_Electronics_ **2026** , _15_ , 2163 

6 of 29 

### _2.1. Review Methodology_ 

This review synthesizes advances in deep learning-based automatic modulation classification (AMC), with an emphasis on methods that operate on raw IQ data and related signal representations. Rather than restricting the survey to a fixed time window, we focus on works that are most relevant to current research trends and practical deployment considerations. 

**Information Sources and Search Strategy.** We drew from major digital libraries including IEEE Xplore, ACM Digital Library, arXiv, and Google Scholar. Search queries combined AMC and RF machine learning terminology with deep learning keywords, such as: “Automatic Modulation Classification”, “RF Machine Learning”, “RF Deep Learning”, “CNN”, “RNN”, and “Transformer”. 

These queries were iteratively refined to capture both foundational and recent contributions. 

Selection Approach. Rather than applying strict inclusion or exclusion filters, we adopted a relevance-driven approach. Papers were selected based on their contribution to understanding deep learning methods for AMC, including architectural innovations, representation choices, and evaluation strategies. Foundational works were included where necessary to provide context, alongside more recent studies reflecting current trends. 

Scope of Reviewed Work. The survey emphasizes studies that explore learning-based modulation classification using raw IQ samples, engineered features, or time–frequency representations. We also include works that highlight practical challenges such as domain shift, low-SNR conditions, and multi-signal environments, even when AMC is part of a broader signal intelligence pipeline. 

Organization of the Review. The selected literature is organized into five major categories: signal representations and datasets, CNN-based models, sequence models (RNNs/LSTMs), transformer-based architectures, and system-level challenges. The goal is not to exhaustively enumerate all prior work, but to synthesize key ideas, trends, and trade-offs that shape modern AMC research and deployment. More importantly, it highlights a path forward that avoids recurring dataset-driven biases and promotes the fusion of novel architectures and approaches. 

### _2.2. Computational Complexity Considerations._ 

Table 2 summarizes the qualitative trade-offs and computational complexity of each signal representation. In this section, we briefly elaborate on how these complexity terms arise from input dimensionality and preprocessing operations. 

We define the following variables for clarity. Let _T_ denote the number of time-domain samples in the input signal (e.g., the length of the IQ sequence). Let _d f_ denote the dimensionality of an engineered feature vector, where typically _d f ≪ T_ . For time–frequency representations, let _W_ denote the short-time Fourier transform (STFT) window size, and let _F_ denote the number of frequency bins produced by each FFT (typically _F ≈ W_ /2 or _W_ depending on implementation). Computational complexity is expressed using Big-O notation _O_ ( _·_ ), which characterizes how computation or memory scales with input size. 

**Raw IQ sequences.** Raw IQ representations are the most memory-efficient, as they operate directly on the original signal without preprocessing. For a sequence of length _T_ with two channels (in-phase and quadrature), the input size scales linearly as 



https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

7 of 29 

No additional transformations are required, making this representation well-suited for real-time and low-latency systems. 

**Engineered features.** Engineered feature representations reduce dimensionality by mapping the signal to a compact feature vector of size _d f_ , yielding an input complexity of 



However, this reduction comes at the cost of preprocessing. Many engineered features rely on spectral analysis (e.g., via the Fast Fourier Transform, FFT) or statistical computations. The FFT has computational complexity 



which arises from the recursive divide-and-conquer structure of the algorithm. Thus, while the model input is smaller, preprocessing introduces additional computational overhead. 

**Image-based encodings.** Image representations such as spectrograms or constellation diagrams significantly increase input dimensionality. A spectrogram generated via STFT produces a two-dimensional representation over time and frequency. If the signal has length _T_ and each time window produces _F_ frequency bins, the resulting representation has size 



This increase in dimensionality leads to substantially higher memory usage and computational cost, particularly when processed using 2D convolutional neural networks or vision transformers. In practice, _F_ scales with the STFT window size _W_ . 

**STFT preprocessing complexity.** The STFT is computed by applying an FFT of size _W_ over sliding windows of the signal. Each FFT has complexity 



If the number of windows is approximately _T_ / _W_ (assuming a fixed stride proportional to _W_ ), the total computational cost becomes 



Thus, STFT preprocessing introduces an additional cost that scales linearly with the signal length but logarithmically with the window size. 

**Summary and implications.** These complexity differences highlight a fundamental trade-off. Raw IQ representations minimize computational and memory cost but require the model to learn invariances directly from data. Engineered features reduce input size at the expense of preprocessing overhead. Image-based encodings provide structured representations that can improve performance in high-SNR conditions, but they incur significantly higher computational and memory costs due to both increased dimensionality ( _O_ ( _T × F_ )) and preprocessing ( _O_ ( _T_ log _W_ )). As a result, while image-based methods may offer accuracy benefits, they are often less suitable for resource-constrained or real-time deployment scenarios. 

https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

8 of 29 

## **3. Signal Model, Task Definitions, and Evaluation Dimensions** 

A typical receiver observes a complex baseband sequence _x ∈_ C<sup>_N_</sup> generated by an unknown modulation _m ∈M_ through an unknown channel and impairments. A common abstraction is 



where _sm_ [ _n_ ] is the transmitted (baseband) signal for modulation _m_ , _h_ [ _n_ ] is the channel impulse response, ∆ _f_ and _ϕ_ represent carrier-frequency and phase offsets, and _w_ [ _n_ ] is ˆ additive noise. AMC seeks a classifier _fθ_ that predicts _m_ = _fθ_ ( **x** ). 

### _3.1. Beyond Single-Signal, Closed-Set Classification_ 

Many public benchmarks assume a single active emitter and a fixed label set. However, real spectra exhibit multiple overlapping signals, intermittent occupancy, and unknown classes. Recent work begins to model multi-signal compositions and radar–communication mixtures, but broader progress will require datasets and metrics that reflect open-set and multi-emitter realities [27]. 

Real-world RF environments often contain multiple overlapping signals, leading to feature entanglement that degrades classification performance. To evaluate robustness under interference, we consider a controlled multi-signal model: 



Interference is regulated using the signal-to-interference ratio (SIR): 



Temporal and spectral overlap are introduced via time shifts _τi_ and frequency offsets _fi_ , enabling fully overlapping, partially overlapping, or multi-band scenarios. Feature entanglement is quantified through performance degradation: 



This framework enables systematic evaluation of model robustness across varying interference conditions and realistic multi-emitter environments. 

### _3.2. Closed-Set vs. Open-Set AMC_ 

Most published benchmarks assume _closed-set_ classification: the label set _M_ is fixed and exhaustive. In practice, receivers can encounter unknown or previously unseen waveforms, mixed radar/communications emissions, and novel protocol variants. Thus, a deployed system benefits from open-set rejection, novelty detection, and the ability to defer decisions when uncertainty is high. Although these aspects are not consistently evaluated, they are increasingly reflected in discussions of “real-life complications,” such as varying signal lengths, different SNR levels, and multi-signal mixtures in the literature [26,27,32]. 

### _3.3. OTA vs. Synthetic Impairments_ 

Deep models trained on idealized simulations can be brittle when the test distribution differs, e.g., due to oscillator offsets, multipath profiles, front-end nonlinearities, or different sampling conditions. Work emphasizing _over-the-air_ evaluation shows that bridging this gap is a first-order challenge for DL AMC [20,21]. In contrast to purely synthetic datasets, over-the-air (OTA) signals incorporate a broad range of real-world impairments that are 

https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

9 of 29 

difficult to fully reproduce in simulation. These include local oscillator (LO) mismatches leading to carrier frequency offset (CFO) and phase noise, symbol rate offset (SRO), and Doppler shifts caused by relative motion. Additionally, multipath propagation introduces delay spread, time-varying channel impulse responses, and fading effects (e.g., Rayleigh or Rician), while hardware imperfections contribute nonlinear distortions, IQ imbalance, and quantization noise. Unlike synthetic datasets that typically assume simplified conditions such as additive white Gaussian noise (AWGN) or idealized fading, OTA measurements inherently capture synchronization errors, frequency drift, and environmental variability, resulting in temporal dilation, phase rotation, and amplitude fluctuations that significantly increase task difficulty and better reflect real-world deployment conditions. Several lines of research incorporate robustness modules, feature transformations, and multi-channel estimation to reduce sensitivity to such shifts [22,23,29]. 

### _3.4. Metrics and Protocols_ 

Most papers report accuracy vs. SNR curves and confusion matrices on RadioML-style datasets . However, operational systems often face non-uniform SNR distributions, changing SNR within a capture, class imbalance, and mixed signal occupancy. Consequently, evaluations that include cross-SNR generalization, cross-dataset transfer, calibration, and out-of-distribution detection are critical, but less common. Distributed sensing adds further constraints, such as limited on-device compute and intermittent connectivity [24]. 

### _3.5. Beyond Communications-Only AMC: Radar and Multi-Signal Mixtures_ 

While many benchmarks focus on communications waveforms, radar emissions (e.g., LFM chirps) and mixed radar–communications spectra are common in practice [25,26]. Radar signal modulation recognition has been explored via fusion-image feature extraction [33–35]. 

More recent work considers mixed datasets that include both radar and conventional communications modulations and explores CNN-based recognition under multicomponent conditions [27]. 

These studies motivate more realistic multi-emitter benchmarks and algorithms that can disentangle overlapping signals rather than assuming a single dominant emitter. 

## **4. Datasets and Signal Representations** 

Benchmark datasets strongly influence architecture choices and reported results. RadioML datasets popularized raw IQ inputs for modulation recognition; multiple generations expand the number of modulation classes, sample length, and channel models. HisarMod2019.1 provides a broader modulation set under controlled conditions and has been used to test modern CNN backbones and ensemble variants.A recurring critique is that public datasets frequently contain _one modulation per capture_ with known center frequency and simplified impairment models, which can overstate real-world readiness. Furthermore, many widely used datasets fail to report critical parameters, such as sampling rate, baud rate, and other key signal characteristics, limiting their ability to capture the true diversity of real-world signals. 

### _4.1. Representations_ 

Three primary representation families recur (as depicted in Figure 2): 

- **Raw IQ sequences:** Used in early end-to-end CNN baselines and later in transformer work. 

- **Engineered features:** Amplitude/phase sequences, spectral features, or wavelet transforms, sometimes used with sequential models or hybrid CNNs [36,37]. 

https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

10 of 29 

- **Image encodings:** Constellation diagrams or time–frequency images (e.g., eye diagrams) that permit reuse of vision CNNs (AlexNet/VGG/ResNet variants) [38]. 

Image encodings can introduce inductive biases and leverage mature vision architectures, but add preprocessing overhead and can assume prior synchronization or segmentation; raw IQ avoids that overhead but may require augmentation to learn invariances. 

These datasets differ in channel realism, modulation diversity, and SNR coverage, with HisarMod2019.1 incorporating more realistic multipath and fading conditions compared to synthetic RadioML datasets. Table 3 presents the number of classes, dataset shapes, and SNR ranges. 

**Table 3.** Common AMC datasets referenced in the reviewed literature. 

|**Dataset**|**# Classes**|**Sample Shape**|**SNR Range (dB)**|
|---|---|---|---|
|RadioML2016.10A [39]|11|2_×_128|_−_20 to 18|
|RadioML2016.10B [40]|11|2_×_128|_−_20 to 18|
|RadioML2016.04C [39]|11|2_×_128|_−_20 to 18|
|RadioML2018.01A [39]|24|2_×_1024|_−_20 to 30|
|HisarMod2019.1 [41]|26|2_×_1024|_−_20 to 18|



### _4.2. Labeling Scope: Modulation Only vs. Richer Parameters_ 

Several adjacent tasks motivate extensions beyond modulation labels. Examples include identifying radio access techniques via time–frequency analysis and CNNs, characterizing adaptive behaviors in IoT links, and recognizing coding parameters under channel errors (e.g., LDPC parameter recognition). While this review focuses on modulation recognition, these works highlight that realistic systems often require multi-attribute inference. 

## **5. A Taxonomy of DL-Based AMC Approaches** 

### _5.1. CNN-Centric Modulation Recognition_ 

CNNs became a standard baseline for AMC because convolution captures local structure in IQ time series and supports highly parallel inference. The seminal “convolutional radio” work demonstrated that compact CNNs can learn discriminative features from raw IQ and compete strongly with classical baselines on RadioML-style data. Subsequent studies explored deeper CNNs, residual architectures, and alternative input transformations [42,43]. 

### _5.2. From Baseline CNNs to Improved Accuracy_ 

A broad set of papers reports CNN variants that improve recognition across SNR or target-specific channel conditions. Examples include cognitive-radio waveform recognition [44], CNNs tailored for complicated channels, and robust VHF modulation recognition [45,46]. Data-driven DL for cognitive radios further emphasizes end-to-end training and scalability [47]. In spectrum monitoring contexts, end-to-end learning from spectrum data has been used for wireless signal identification beyond a narrow modulation set, highlighting the potential for broader label spaces and sensing conditions [25]. 

### _5.3. Robustness via Correction and Auxiliary Features_ 

Several works attempt to explicitly address the mismatch between training and deployment. Parameter-estimation-and-transformation models aim to normalize impairments before classification. Learnable distortion correction modules provide end-to-end trainable front-ends that can mitigate distortions without hard-coded signal processing blocks. Blind channel identification features can be fused with deep networks for generalized recognition under unknown channels [28]. Over-the-air evaluation studies emphasize that 

https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

11 of 29 

these robustness ideas should be validated on realistic hardware channels, not only on simulated impairments. 

### _5.4. Alternative Feature Extractions and Hybrid Encodings_ 

Wavelet-assisted CNNs combine time–frequency localization with learned features. Time–frequency analysis paired with CNNs has been used to identify radio access techniques. Constellation-diagram-based pipelines treat AMC as image classification and leverage strong vision inductive biases. Radon-transform-based image features combined with CNNs further extend this direction [48]. The benefit of image-like encodings is access to mature vision backbones; the tradeoff is sensitivity to preprocessing, potential loss of phase continuity, and additional runtime overhead. 

The performance of Radon transform-based representations reflects a tradeoff between noise suppression and information loss. While the projection operation enhances robustness by averaging noise and emphasizing global structural features, it simultaneously reduces spatial resolution and eliminates phase continuity, which are critical for distinguishing highorder modulation schemes with densely packed constellations. As a result, Radon-based features provide consistent gains at moderate to high SNR, but exhibit mixed performance at low SNR and for higher-order modulations, where the loss of fine-grained discriminative information can outweigh the benefits of noise reduction. 

In contrast, transformer-based models avoid fixed projections and instead learn representations directly from the signal, preserving both spatial and temporal dependencies. By leveraging attention mechanisms, they can adaptively emphasize coarse global structure under low SNR conditions or fine-grained constellation details at higher SNR. Furthermore, a multimodal approach can be employed in which raw IQ sequences, constellation images, and Radon transform representations are jointly provided to the model. In this setting, the Radon transform acts as an inductive bias that promotes robustness to noise, while the raw and constellation representations preserve detailed spatial and phase information. Such complementary fusion enables improved performance across a wider range of SNRs and modulation orders, combining the strengths of noise-resistant projections with information-rich signal representations. 

### _5.5. Architectural Variations: Dilation, Dropout, and Fusion_ 

To increase the receptive field without excessive depth, dilated CNNs have been proposed for modulation recognition under low SNR. Regularization choices such as denselayer dropout have been explored to reduce overfitting and improve generalization [49]. Multi-feature fusion (e.g., combining multiple learned features or representations) has also been reported to improve accuracy. Related work combines multiple neural networks or multi-scale designs to improve performance on larger modulation sets. 

### _5.6. Efficiency and Deployment-Oriented CNNs_ 

Practical spectrum monitoring motivates lighter models and faster inference. Lightweight CNN architectures reduce parameters and inference time while aiming to preserve accuracy on RadioML benchmarks [50]. Semi-supervised CNNs have been used to reduce labeling burden when identifying interference sources, reflecting the broader need for label-efficient learning in realistic monitoring pipelines [19]. Distributed sensing and low-cost deployments also motivate model compression and aggregation strategies across sensors [51,52]. 

## **6. Sequence Models: RNN and LSTM Approaches** 

RNNs and LSTMs explicitly model temporal dependencies and have been applied to AMC on RadioML benchmarks. Early work reported competitive accuracy with recurrent 

https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

12 of 29 

architectures for modulation recognition [53]. LSTM-based networks can, in principle, capture longer-range dependencies than fixed-size convolution kernels, but incur higher computational cost and limited parallelism compared to CNNs and transformers. 

A recurring theme is representation choice: passing raw IQ alone can be less effective than feeding amplitude/phase or frequency-domain features that align with the recurrent model’s temporal inductive bias. In addition, sampling conditions (e.g., samples per symbol) can vary across real-world captures, motivating training strategies that span multiple sampling regimes and heterogeneous sensors. Overall, LSTMs remain useful baselines and can complement CNN features, but transformer models increasingly dominate where training data is abundant and parallel computing is available [54,55]. 

## **7. Attention Mechanisms and Transformers** 

Attention mechanisms model long-range dependencies by learning content-based interactions across sequence elements. The transformer architecture replaces recurrence with self-attention and feedforward blocks [56]. Let **Z** _∈_ R<sup>_T×d_</sup> denote the input token embeddings, where _T_ is the sequence length and _d_ is the embedding dimension. The attention mechanism computes 



where _Q_ = _ZWQ_ , _K_ = _ZWK_ , and _V_ = _ZWV_ are the query, key, and value matrices, respectively. Here, _WQ_ , _WK_ , and _WV_ are learned projection matrices, and _dk_ denotes the dimensionality of the key vectors. This formulation enables global context modeling with efficient parallel computation, making transformers suitable for long RF sequences and real-time analysis. By adaptively weighting signal segments, they capture long-range dependencies beyond the reach of convolutional or recurrent models. 

This structure supports global context aggregation and parallel training (can heavily leverage modern GPU-based parallel computing), making it attractive for long RF captures and real time analysis. 

### _7.1. Transformer-Based AMC_ 

Transformer AMC models typically tokenize IQ sequences (or patches of derived representations), add positional information, and apply multi-head self-attention to capture global context. Reported results suggest competitive or improved performance relative to CNN/LSTM baselines on RadioML-style datasets, particularly when model capacity and training data are sufficient [17,18,57]. 

However, transformers are often _data-hungry_ : in low-SNR regimes where discriminative information is weak, accuracy can remain limited without additional augmentation or explicit impairment handling. The broader transformer literature suggests that pretraining and scale can compensate for data hunger; an open question is how best to translate these ideas to RFML under constrained labeled data. Furthermore, a spectrogram, which captures both time and frequency information, can be represented as an image and processed using transformer-based architectures such as vision transformers (ViT). 

Transformer models are not a single, uniform architecture but a flexible framework with many design variations that significantly affect performance. Key design choices include how input data is segmented into tokens, the number of tokens used to represent a signal or sequence, and the degree of overlap between tokens. For example, in signal processing tasks like AMC, one can divide IQ data into fixed-length segments (tokens), and optionally allow overlap between adjacent segments to preserve temporal continuity. The size of each token determines the granularity of local features captured, while the total num- 

https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

13 of 29 

ber of tokens influences the model’s ability to learn long-range dependencies. These choices introduce trade-offs between computational cost, resolution, and contextual awareness, making the tokenization strategy a critical component of transformer-based models. 

In addition to tokenization strategies, there are many transformer variants tailored to different applications and learning paradigms. Models such as BERT (Bidirectional Encoder Representations from Transformers) focus on bidirectional context and are widely used for representation learning, while others like GPT emphasize autoregressive generation [58]. In engineering and signal-processing contexts, transformers may be adapted with custom embeddings, positional encodings, or hybrid architectures that combine convolutional layers with attention mechanisms. This diversity highlights that transformer models should be viewed as a broad family of architectures rather than a single fixed design, with performance heavily dependent on how the model is configured for the specific data and task. 

To further clarify these design trade-offs, practical tokenization configurations are typically chosen within specific ranges depending on sequence length and application constraints. For RF-based AMC tasks with IQ sequences of length _T_ = 128–1024, common design choices include: 

- Token length: 8/16/32/64 samples per token; 

- Number of tokens: 128/64/32/16 tokens per sequence; 

- Overlap: 50% between adjacent tokens. 

Smaller token lengths provide finer temporal resolution and can improve classification performance for rapidly varying signals; however, excessively small tokens may lack sufficient contextual information, leading to degraded performance. Conversely, larger tokens reduce computational load but may obscure short-duration signal features and reduce sensitivity to fine-grained temporal patterns. 

Introducing overlap between tokens helps preserve temporal continuity and mitigates boundary effects, particularly in low-SNR or highly dynamic signal environments. For example, transformer-based AMC models commonly employ a step size of _w_ = _l_ /2, corresponding to a 50% overlap between adjacent tokens, which improves classification performance compared to non-overlapping segmentation. 

Empirical results indicate a trade-off between token size and performance, where accuracy increases with token size up to a moderate range and then degrades for larger values. In practice, token lengths of 16–32 samples provide the best balance between local feature resolution and contextual representation, while overlapping tokenization can further improve performance by approximately 3–6%. 

### _7.2. Time–Frequency Attention and Hybrid CNN-Attention Designs_ 

Rather than replacing convolution, some work adds attention to CNN backbones to emphasize discriminative regions in time–frequency space [59]. 

Hybrid designs aim to combine CNN locality (robust local feature extraction) with attention’s ability to relate distant parts of a capture. These hybrids can reduce parameter count while improving recognition under varying SNR and class sets. This approach is particularly well-suited for modulation detection, given the wide range of modulation schemes, each exhibiting distinct local and global features [60]. 

Table 4 summarizes the advantages and limitations of different deep learning models for AMC. 

### _7.3. Transformer Variants for IoT and Binary Classification_ 

IoT monitoring introduces practical constraints such as limited power and compute resources, bursty transmissions, and highly heterogeneous device characteristics. Trans- 

https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

14 of 29 

former variants have been proposed to enhance recognition performance in IoT-oriented AMC settings, complementing earlier work on low-cost distributed sensors for signal classification [18,24,25]. 

**Table 4.** Advantages and disadvantages of DL network models. 

|**DL Model**|**Advantages**|**Disadvantages**|
|---|---|---|
|CNN|Learns local features and translation invariance; eff-<br>cient and highly parallelizable; robust to small shifts<br>and noise;_linear complexity O_(_T · k · C_in_· C_out)|Requires fxed-size inputs; limited ability to model<br>long-range dependencies; may need deeper architec-<br>tures or large receptive felds|
|RNN|Captures temporal dependencies; processes sequential<br>data; suitable for time-series modeling;_linear complexity_<br>_O_(_T · d_<sup>2</sup>)|Suffers from vanishing and exploding gradients; lim-<br>ited long-term memory; slow training due to sequential<br>processing|
|LSTM|Handles long-term dependencies; improved gradient<br>fow via gating mechanisms; more stable than vanilla<br>RNNs;_higher sequential complexity O_(_T · d_<sup>2</sup>)|Higher computational complexity; slower training; less<br>parallelizable than CNNs and transformers|
|Transformer|Models long-range dependencies using self-attention;<br>highly parallelizable; captures global context effec-<br>tively;_quadratic complexity O_(_T_<sup>2</sup> _· d_)|High computational and memory cost; data-hungry;<br>sensitive to tokenization and architectural design|



Unlike conventional communication systems, IoT environments operate under stringent energy and hardware limitations, often relying on battery-powered or energyharvesting devices that must function for extended periods without maintenance. These constraints restrict model complexity, memory usage, and inference latency, making heavyweight architectures impractical. Additionally, IoT signals are typically short, sporadic, and transmitted over noisy and dynamic channels, with significant variability across devices and deployment conditions. This combination of resource constraints and signal diversity makes IoT-based modulation classification uniquely challenging, requiring models that are not only accurate but also lightweight, adaptive, and robust to real-world non-idealities. 

Building on these IoT-specific constraints, binary transformer architectures have been explored as a practical alternative for modulation recognition in resource-constrained and dynamic environments. Rather than relying on a single large multi-class model trained across many modulation types, binary transformers focus on detecting a single signal of interest within multi-signal, mixed-frequency conditions. This modular design aligns naturally with IoT deployments, where only a subset of signals may be relevant at any given time, allowing selective activation of lightweight models and reducing unnecessary computation. Furthermore, transfer learning enables incremental adaptation of these detectors as new devices, channels, or interference patterns emerge, avoiding the need for costly retraining of a monolithic model. These characteristics make binary transformer approaches particularly well-suited for scalable, real-world IoT monitoring systems. 

From a systems perspective, this paradigm also introduces practical considerations in runtime behavior and decision integration. In multi-signal IoT environments, overlapping transmissions are common, and multiple detectors may respond simultaneously. Rather than treating this as a failure mode, the framework supports flexible resolution strategies such as confidence-based selection, calibrated thresholds, or multi-label interpretation, depending on the application requirements. Importantly, runtime efficiency can be maintained through selective detector activation and parallel execution, ensuring that resource usage scales with operational demand rather than the total number of possible classes. These system-level design choices highlight the importance of co-designing models, sensing hardware, and communication protocols, enabling robust and adaptive signal recognition in evolving IoT ecosystems. Table 5 compares deep learning models for automatic modulation classification across datasets. 

https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

15 of 29 

**Table 5.** Comparison of deep learning models for automatic modulation classification across datasets. 

|**Reference**|**Model**|**Architecture**|**Dataset**|**SNR (dB)**|**Metric**|
|---|---|---|---|---|---|
|_Convolutional Radio Modulation_<br>_Recognition Networks_[9]|CNN|ConvNet|RML2016.10a|_−_20 to 20|Accuracy: _∼_80–100%<br>(high SNR)|
|_Deep Architectures for_<br>_Modulation Recognition_[42]|CNN|ResNet, Inception, CLDNN,<br>baseline CNN|RML2016.10a|_−_20 to 20|Accuracy: _∼_70–95%|
|_Deep Learning Models for_<br>_Wireless Signal_<br>_Classifcation_[24]|RNN|LSTM / GRU|RML2016.10a, Custom<br>Modifed Dataset|_−_20 to 18|Accuracy: _∼_70–95%|
|_Ensemble CNN Models_[61]|Ensemble|Multiple CNNs|HisarMod2019.1|_−_20 to 18|Accuracy: _∼_80–100%|
|_OTA Radio Signal_<br>_Classifcation_[20]|Traditional Deep Learning<br>and CNN|Gradient Boosted Trees SVM<br>VGGNet RESNET|OTA (SDR)|_−_20 to 30|Accuracy: _∼_40–97% (Channel<br>Condition Dependent)|
|_OTA in Fading Channels_[21]|CNN|6 Layer CNN|OTA (Synthetic radio<br>communications<br>signals/SDR)|0 to 30|Accuracy: _∼_80–100%|
|_Signal Modulation Classifcation_<br>_Based on Transformer_<br>_Network_[17]|Transformer|Self-attention|RML2016.04C RML2016.10a<br>RML2018.01a|_−_20 to 30|Accuracy: _∼_80–90%|
|_Enhancing Automatic_<br>_Modulation Recognition for IoT_<br>_Using Transformers_[18]|Transformer|Self-attention|RML2016.10b CSPB.ML.2018|_−_20 to 40|F1-score: _∼_65%|
|_A Novel Dual-Component_<br>_Radar-Signal Modulation_<br>_Recognition Method Based on_<br>_CNN-ST_[27]|Hybrid Model|CNN + Transformer|CustomDataSet|_−_10 to 10|Accuracy: _∼_60–90%<br>(Depending on<br>Signal Overlap)|
|_Transfer Learning Guided Noise_<br>_Reduction for Automatic_<br>_Modulation Classifcation_[62]|RNN|Gated Recurrent Unit (GRU)|CustomDataSet|_−_10 to 18|Accuracy: _∼_40–90%<br>(Depending on SNR)|



https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

16 of 29 

#### **Table 5.** _Cont._ 

|**Reference**|**Model**|**Architecture**|**Dataset**|**SNR (dB)**|**Metric**|
|---|---|---|---|---|---|
|_Application of a Transfer_<br>_Learning Model Combining_<br>_CNN and Self-Attention_<br>_Mechanism in Wireless Signal_|Hybrid Model|CNN + Transformer|CustomDataSet|_−_15 to 25|Accuracy: _∼_40–90%<br>(Depending on SNR)|
|<br>_Recognition._ [59]||||||
|_A Learnable Distortion_<br>_Correction Module for_<br>_Modulation Recognition._[22]|Physics- Based CNN|CNN + CFO/STO Correction<br>Module|RML2016.10a|_−_20 to 18|Accuracy: _∼_10–90%<br>(Depending on SNR)|
|_Convolutional Neural Network_||||||
|_and Multi-Feature Fusion for_<br>_Automatic Modulation_|CNN|Multi-Feature CNN|RML2016.10a|_−_20 to 18|Accuracy: _∼_20–100%<br>(Depending on SNR)|
|_Classifcation_[35]||||||
|_Fusion Methods for CNN-Based_|||||Accuracy: _∼_10–100%|
|_Automatic Modulation_|CNN|Fusion-Based CNN|Custom Data|_−_20 to 30|(Depending on SNR and|
|_Classifcation_[33]|||||Fusion Strategy)|



https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

17 of 29 

It is important to note that the reported performance metrics are not directly comparable across studies. Many works evaluate their models under different signal-to-noise ratio (SNR) ranges, modulation types, utilize distinct datasets (synthetic, over the air, or cross-domain), and adopt varying preprocessing techniques and train–test splits. Furthermore, model performance is often influenced by extensive hyperparameter tuning, including architectural choices, token or sequence lengths, and optimization strategies. As a result, the reported accuracy or F1-score values should be interpreted as indicative rather than absolute, and direct numerical comparisons across papers may not reflect true relative performance. 

## **8. Computational Complexity and FLOP Analysis** 

To provide a quantitative comparison of computational cost across model architectures, we estimate the number of multiply–accumulate (MAC) operations required for inference. One MAC corresponds to approximately two floating-point operations (FLOPs), allowing direct conversion between the two metrics. 

### Notation and Definitions 

Let _T_ denote the sequence length, i.e., the number of input samples (e.g., IQ samples) or tokens processed by the model. Let _d_ denote the model dimension (e.g., hidden size or embedding dimension). For convolutional models, _C_ in and _C_ out denote the number of input and output channels, respectively, and _k_ denotes the kernel size. For sequence models, _d_ in denotes the input feature dimension per timestep (e.g., _d_ in = 2 for raw IQ inputs with in-phase and quadrature components). 

### _8.1. LSTM Complexity_ 

An LSTM cell consists of four gating operations (input, forget, output, and candidate), each involving matrix multiplications of the form: 



The number of MACs per timestep is approximated as: 



### where 

- _d_ in _· d_ corresponds to the input-to-hidden transformation; 

- _d · d_ corresponds to the hidden-to-hidden transformation; 

- the factor of 4 accounts for the four gates in the LSTM cell. 

For a sequence of length _T_ , the total complexity becomes: 



Intuition: The dominant cost arises from repeatedly transforming the hidden state of size _d_ at every timestep. Since this involves dense matrix multiplications, the cost scales quadratically with _d_ and linearly with _T_ . Additionally, LSTMs process data sequentially, which limits parallelism and increases latency in practice. 

### _8.2. CNN Complexity_ 

For a 1D convolutional layer, the number of MACs is given by: 



https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

18 of 29 

where 

- _T_ is the number of positions (sequence length); 

- _k_ is the kernel size (number of neighboring samples each filter observes); 

- _C_ in is the number of input channels; 

- _C_ out is the number of filters (output channels). This results in complexity: 



**Intuition:** At each of the _T_ positions, the model applies _C_ out filters, each looking at _k_ neighboring samples across _C_ in channels. Since _k_ is typically small (e.g., 3–7), the overall complexity scales linearly with _T_ , making CNNs computationally efficient and highly parallelizable. 

### _8.3. Transformer Complexity_ 

The dominant cost in transformer models arises from the self-attention mechanism, which computes pairwise interactions between all tokens. Let _Z ∈_ R<sup>_T×d_</sup> denote the input sequence, where _T_ is the number of tokens and _d_ is the embedding dimension. 

Query, Key, and Value Projections 

The input is first linearly projected into query, key, and value representations: 

_Q_ = _ZWQ_ , _K_ = _ZWK_ , _V_ = _ZWV_ (11) where _WQ_ , _WK_ , _WV ∈_ R<sup>_d×d_</sup> are learned projection matrices. Each projection involves a matrix multiplication of the form: ( _T × d_ ) _·_ ( _d × d_ ) _→_ ( _T × d_ ) (12) 

The number of multiply–accumulate (MAC) operations for a single projection is: 



https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

19 of 29 

This also requires: 



Thus, the total attention cost is: 



Overall Complexity 

Combining the projection and attention costs, the total complexity becomes: 



**Intuition:** The key computational bottleneck is that each token attends to every other token, leading to quadratic scaling with sequence length ( _T_<sup>2</sup> ). This enables global context modeling but becomes expensive for long sequences. The projection terms scale similarly to dense layers and are typically secondary compared to the attention cost when _T_ is large. 

### _8.4. Practical FLOP Estimates_ 

To justify the reported FLOP ranges, we provide representative calculations using typical AMC settings. We assume raw IQ inputs with _d_ in = 2, sequence length _T_ = 128–1024, and model dimension _d_ = 64–256. One MAC is counted as approximately 2 FLOPs. 

CNN Example 

Consider a 1D CNN layer with: 



The number of MACs is: 



Converting to FLOPs: 



For deeper CNNs (e.g., 3–5 layers with increasing channels), this scales to approximately: 



**Interpretation:** Each layer is inexpensive because _k_ is small and computation scales linearly with _T_ . Depth increases cost moderately. 

LSTM Example 

Assume: 



MACs per timestep: 



Total MACs over sequence: 



https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

20 of 29 

FLOPs: 

_≈_ 2 _·_ 8.52 _×_ 10<sup>6</sup> _≈_ 17 MFLOPs (29) 

For these LSTM models (depending on design), this reduces to: 



**Interpretation:** The _d_<sup>2</sup> term dominates, making LSTMs significantly more expensive than CNNs, especially as hidden size increases. 

Transformer Example 

Assume tokenized input: 



Self-attention cost: 



Projection cost: 



Total MACs: 



FLOPs: 



For smaller _T_ or _d_ , this reduces to: 



**Interpretation:** The _T_<sup>2</sup> term from attention dominates for long sequences, making transformers more expensive than CNNs and often comparable to or higher than LSTMs per layer. 

Summary 

These calculations justify the reported ranges: 

- CNNs: _∼_ 0.5–2 MFLOPs (multiple lightweight layers); 

- LSTMs: _∼_ 1–20 MFLOPs (depending on _d_ and _T_ ); 

- Transformers: _∼_ 5–20 MFLOPs per layer (dominated by attention). 

**Interpretation:** CNNs are the most efficient due to linear scaling and high parallelism. LSTMs incur higher latency due to sequential processing despite moderate FLOPs. Transformers offer strong modeling capacity through global interactions but exhibit higher computational cost due to quadratic scaling with sequence length. 

These quantitative results complement the qualitative trade-offs summarized in Table 4. 

## **9. Ensemble Models and Transfer Learning** 

Ensemble learning combines multiple base learners to reduce variance and mitigate local minima; for AMC, ensembles can average predictions across architectures or across SNR-specialized experts. 

Ensembles of CNN backbones have been reported to improve accuracy on HisarMod2019.1 and related datasets [61]. Fusion strategies for CNN-based AMC include 

https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

21 of 29 

feature-level and decision-level fusion, often trading computational cost for accuracy gains [33–35]. Combining multiple neural networks has also been studied as a way to improve generalization across modulation sets and SNR conditions [63]. 

Ensembles of CNN backbones achieve higher accuracy not simply because they contain more parameters, but because they reduce variance through the aggregation of diverse models. Increasing the size of a single model, such as a CNN, typically raises model capacity but can also increase sensitivity to dataset-specific patterns and noise, especially in RF settings with limited or highly variable data. In contrast, ensembles combine predictions from multiple independently trained CNN architectures (e.g., ResNet, MobileNet, SqueezeNet), each of which learns slightly different feature representations. By averaging these outputs, the ensemble effectively cancels out individual model errors, leading to improved robustness across varying SNR levels, fading conditions, and frequency offsets present in HisarMod2019.1. 

While multi-feature designs contribute to improved feature extraction within a single CNN by capturing both fine-grained and coarse signal structures, they are not the primary reason for the observed performance gains. These designs enhance intra-model representation, whereas ensembles introduce inter-model diversity, which has a stronger impact on generalization. The combination of heterogeneous architectures allows the system to capture complementary features and reduces overfitting, resulting in more stable and reliable predictions. Therefore, the performance improvement is driven mainly by variance reduction and model diversity rather than an increase in parameter count, with multi-scale design providing a secondary, supporting benefit. 

Domain adaptation is critical in AMC, as models trained on one signal distribution often fail under different channel, noise, or hardware conditions. By aligning feature representations across domains, these methods improve generalization to real-world environments. Recent work has explored the use of transfer learning to improve automatic AMC under challenging wireless channel conditions. One study proposes a model that combines convolutional neural networks (CNNs) with a self-attention mechanism, allowing the network to better capture both local signal features and long-range dependencies within wireless signal representations. This architecture improves feature extraction and classification performance by leveraging transfer learning to reuse knowledge learned from related datasets. Another study investigates transfer learning as a tool for guiding noise reduction in AMC systems, where knowledge from pre-trained models is used to improve signal denoising and classification performance in low signal-to-noise ratio environments. During training, noise is progressively introduced into the data, allowing the model to learn features that distinguish signal from noise. As a result, the pretrained weights inherently capture noise-reduction capabilities and provide a strong foundation for further training. Together, these approaches demonstrate how transfer learning can enhance robustness, improve feature representation, and increase classification accuracy for wireless signal recognition tasks [59,62]. 

## **10. Practicality and Sustainability** 

Beyond the model family, several practical factors repeatedly determine whether published gains translate to new settings. 

### _10.1. Training Data Volume, Augmentation, and Synthetic-to-Real Gaps_ 

Synthetic datasets enable controlled sweeps over SNR and modulation classes, but the learned decision boundary can encode simulator-specific artifacts rather than robust modulation cues. Over-the-air studies show that training on realistic hardware and channel effects is important, and that models can degrade when those effects are absent from 

https://doi.org/10.3390/electronics15102163 



<!-- Start of picture text -->
dB<br>Io |F[LhLhLULULULULULULULULULULTLTLTSC™CtCti‘CSCSCCSCCC<br>0 3 6 9 12 15 8<br>50<br>pitet eenecaenentspears tis gi Mg e on mn Fee: 4<br>| MRR BSI. 6 eal oe<br>® 20 bE<br>10 - et ss aes ia<br>: came<br>Rae<br>,eens‘ BAKER Gear5 GeersGennes Oe BE Bonen ge |<br>ty) ; cH i : : .<br>Be Sch<br>; sina<br>0 5 10 15 20 28<br>Time<br><!-- End of picture text -->

_Electronics_ **2026** , _15_ , 2163 

23 of 29 

Furthermore, modern architectures such as transformers and vision-based models rely on structured representations like spectrograms, requiring effective extraction of relevant time–frequency features. In multi-signal environments, overlapping transmissions can lead to interference, feature entanglement, and degraded separability between modulation classes. This makes multi-signal interference one of the most significant and under-addressed pitfalls in current AMC research. 

Finally, SNR remains a fundamental limitation. Signals below the noise floor may not be reliably detected or represented in preprocessing stages, preventing downstream models from learning meaningful features. Consequently, benchmarking that does not explicitly account for low-SNR conditions or detection failures may overestimate realworld performance. Table 6 summarizes common benchmarking pitfalls in DL-based AMC studies. 

**Table 6.** Benchmarking checklist for DL-based AMC studies (summary of recurring pitfalls). 

|**Pitfall**|**Impact**|**What to Report**|
|---|---|---|
|Unclear dataset versioning|Results are diffcult to reproduce and compare<br>across studies|Dataset version, number of classes, sample<br>length, and generation procedure|
|SNR imbalance|Infated or misleading accuracy due to<br>dominance of high-SNR samples|Train/test SNR distribution and per-SNR<br>accuracy curves|
|Preprocessing variability (TF, constellations)|Hidden biases and inconsistent feature<br>representations|Exact preprocessing pipeline and parameters<br>(e.g., STFT window, normalization)|
|No cross-domain testing|Unknown robustness under real-world<br>deployment conditions|Cross-dataset evaluation and over-the-air<br>(OTA) testing|
|Ignoring calibration uncertainty|Overconfdent predictions and unreliable<br>decision thresholds|Calibration method (e.g., temperature scaling)<br>and rejection criteria|
|Single-signal assumption|Unrealistic performance in environments with<br>overlapping signals|Evaluation on multi-signal or<br>interference scenarios|
|Synthetic-only training data|Poor generalization to real-world RF due to<br>domain shift|Use of OTA data or domain<br>adaptation techniques|
|Lack of channel variability|Models fail under different propagation<br>conditions (fading, Doppler, offsets)|Channel models used and impairment settings|
|Signal parameter variation (not modeled)|Performance degradation due to unmodeled<br>variations in signal parameters|Baud rate, sampling rate, sideband effects, RF<br>measurement errors, and front-end components<br>(modulator/demodulator, imaging artifacts)|
|Fixed input assumptions|Reduced robustness to varying sampling rates,<br>symbol lengths, or bandwidths|Input confguration and preprocessing strategy|
|Ignoring computational constraints|Models may be impractical for real-time or<br>edge deployment|Model size, FLOPs, inference latency, and<br>hardware setup|
|Limited evaluation metrics|Accuracy alone does not refect real-world<br>performance|Additional metrics (precision/recall, confusion<br>matrix, SNR-wise results)|
|Class imbalance|Bias toward dominant modulation classes|Class distribution and balancing strategy|



## **11. Open Problems and Research Directions** 

### _11.1. Robustness, Data Realism, and Deployment Constraints_ 

Generalization across hardware platforms, channel statistics, sampling rates, and carrier offsets remains a central barrier to deploying AMC systems in real-world environments. Models trained on controlled or synthetic datasets often fail to transfer due to distribution shifts introduced by front-end impairments, propagation effects, and device-specific characteristics. This challenge is further compounded by the fact that many widely used datasets assume simplified conditions, such as single-signal scenarios, idealized noise models, and fixed SNR distributions, which can lead to overly optimistic performance estimates. 

Low-SNR conditions exacerbate these issues. As the signal-to-noise ratio decreases, modulation-specific structure becomes increasingly obscured, making it difficult for models 

https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

24 of 29 

to extract reliable features. Even high-capacity architectures such as transformers struggle when the signal is dominated by noise. Approaches that incorporate denoising, equalization, or impairment-aware objectives may help, but introduce trade-offs regarding whether such operations should be explicitly modeled or learned end-to-end. In addition, methods that rely on auxiliary information (e.g., SNR estimates or channel state) may not generalize well when such information is unavailable or unreliable. 

To improve robustness, data augmentation strategies that simulate realistic impairments (e.g., frequency offsets, phase noise, timing jitter, and multipath effects) are increasingly important. Self-supervised and contrastive pretraining on large-scale unlabeled RF data also offer a promising direction for learning invariant and transferable representations. Modular architectures that incorporate learnable front-end correction can further reduce sensitivity to domain mismatch by embedding signal processing priors into the model. 

From an evaluation standpoint, reported performance is often highly sensitive to dataset construction, including train/test splits, SNR balancing, preprocessing pipelines, and class distributions. As a result, comparisons across studies are frequently inconsistent. Standardized reporting practices—such as clearly specifying dataset versions, impairment models, preprocessing steps, calibration methods, and cross-domain evaluation protocols—are essential for improving reproducibility and ensuring that reported gains translate to realistic settings. Given the increasing availability of RF data, semi-supervised learning approaches [19] are particularly well-suited for leveraging unlabeled data while reducing annotation costs. 

Practical deployment introduces additional constraints related to latency, power consumption, and memory usage. Spectrum monitoring systems and embedded receivers require models that can operate efficiently under limited resources. Lightweight architectures [50], along with techniques such as pruning, quantization, and model compression, provide pathways toward efficient inference, but often involve trade-offs between accuracy and robustness. In distributed sensing environments, additional challenges arise from communication overhead, heterogeneous sensor quality, and limited labeling. Collaborative and adaptive approaches, including online multi-feature classification [65], may help address these issues, but require careful design to maintain stability and avoid performance degradation over time. 

Overall, bridging the gap between controlled benchmarks and real-world deployment requires a unified perspective that jointly considers robustness, data realism, low-SNR performance, and system-level constraints. 

### _11.2. Integrating DL with Classical Signal Processing_ 

There exists substantial domain knowledge in classical signal processing that remains underexplored in DL-based RF classification systems. Established techniques such as filtering, Fourier transforms, and discrete wavelet transforms provide structured and interpretable representations of spectral and temporal characteristics [25,29,30,36]. These methods can serve as informative priors that guide learning, particularly in low-data or low-SNR regimes. 

Additionally, advanced tools such as polyphase channelization enable selective analysis of signals within specific frequency sub-bands, offering improved interpretability and spectral isolation [66]. Integrating these principled signal processing methods with modern learning architectures presents a practical and promising direction for future research [66,67]. This direction aligns with the broader paradigm of physics-aware machine learning model design, where domain-specific signal processing knowledge is systematically integrated into deep learning architectures. 

https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

25 of 29 

## **12. Conclusions** 

Deep learning has significantly advanced automatic modulation classification (AMC) by enabling end-to-end learning from raw and transformed RF signal representations. This review highlights that performance in AMC is not solely determined by model architecture, but is fundamentally shaped by the interplay between signal representation, dataset design, and evaluation methodology. Raw IQ representations offer efficiency and flexibility but require large datasets to learn invariances, while engineered features provide robustness at the cost of manual design. Image-based encodings enable the use of powerful vision architectures but introduce additional preprocessing overhead and increased computational cost. 

Across model families, CNNs remain strong and efficient baselines due to their locality and scalability, LSTM-based models provide temporal modeling capabilities but are computationally expensive and less parallelizable, and transformer-based approaches enable global context modeling at the cost of higher data and computational requirements. However, as emphasized throughout this work, reported performance gains are often tightly coupled to dataset characteristics, SNR ranges, preprocessing choices, and training strategies, making direct comparisons across studies difficult. 

A central finding of this review is that current benchmarks often fail to capture real-world RF conditions. Many datasets assume single-signal scenarios, controlled impairments, and fixed distributions, which can overestimate model performance. In practical environments, challenges such as domain shift, low-SNR conditions, multi-signal interference, and open-set recognition significantly impact reliability. As a result, improving generalization and robustness remains a primary challenge for deploying AMC systems in operational settings. 

Future progress in AMC will depend on three key directions: (i) the development of more realistic and diverse datasets, including over-the-air evaluations and multi-signal scenarios; (ii) methods that explicitly address domain generalization, low-SNR robustness, and uncertainty handling; and (iii) system-aware model design that balances accuracy with computational and latency constraints for edge deployment. 

In addition, there remains substantial untapped potential in integrating classical signal processing with deep learning-based RF classification systems. Established techniques such as filtering, Fourier transforms, and discrete wavelet transforms provide structured representations of spectral and temporal characteristics, while advanced methods such as polyphase channelization enable selective analysis of signals within specific frequency sub-bands. Bridging these principled signal processing approaches with modern learning architectures represents a practical and promising direction for improving robustness, efficiency, and real-world applicability. 

**Author Contributions:** Conceptualization, A.S.T. and M.I.; methodology, A.S.T.; software, A.S.T.; writing—original draft, A.S.T.; writing—review and editing, A.S.T. and M.I.; supervision, M.I. All authors have read and agreed to the published version of the manuscript. 

**Funding:** This research received no external funding. 

**Data Availability Statement:** No new data were created or analyzed in this study. 

**Conflicts of Interest:** The authors declare no conflicts of interest. 

## **Abbreviations** 

AMC Automatic Modulation Classification CNN Convolutional Neural Network RNN Recurrent Neural Network 

https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

26 of 29 

LSTM Long Short-Term Memory GRU Gated Recurrent Unit Transformer Attention-based neural network architecture ViT Vision Transformer SNR Signal-to-Noise Ratio SIR Signal-to-Interference Ratio RF Radio Frequency IQ In-phase and Quadrature SOI Signal of Interest OTA Over the Air LO Local Oscillator CFO Carrier Frequency Offset SRO Sampling Rate Offset AWGN Additive White Gaussian Noise DL Deep Learning FEC Forward Error Correction RAT Radio Access Technology FFT Fast Fourier Transform STFT Short-Time Fourier Transform MAC Multiply–Accumulate Operation FLOPs Floating Point Operations 

## **References** 

1. Kufakunesu, R.; Hancke, G.P.; Abu-Mahfouz, A.M. A Survey on Adaptive Data Rate Optimization in LoRaWAN: Recent Solutions and Major Challenges. _Sensors_ **2020** , _20_ , 5044. [CrossRef] 

2. Thakur, A.S.; Imtiaz, M.H. Long Range (LoRa) Agriculture Network in Northern New York: A Scoping Review. In Proceedings of the 2025 IEEE 16th Annual Ubiquitous Computing, Electronics & Mobile Communication Conference (UEMCON), Yorktown Heights, NY, USA, 22–24 October 2025; pp. 374–381. [CrossRef] 

3. Bahloul, M.R.; Yusoff, M.Z.; Abdel-Aty, A.-H.; Saad, M.N.M. An Efficient Likelihood-Based Modulation Classification Algorithm for MIMO Systems. _arXiv_ **2016** , arXiv:1605.07505. [CrossRef] 

4. Jin, X.; Zhou, X. A new likelihood-based modulation classification algorithm using MCMC. _J. Electron._ **2012** , _29_ , 17–22. [CrossRef] 

5. Dobre, O.A.; Abdi, A.; Bar-Ness, Y.; Su, W. Survey of Automatic Modulation Classification Techniques: Classical Approaches and New Trends. _IET Commun._ **2007** , _1_ , 137–156. [CrossRef] 

6. Xiao, W.; Luo, Z.; Hu, Q. A Review of Research on Signal Modulation Recognition Based on Deep Learning. _Electronics_ **2022** , _11_ , 2764. [CrossRef] 

7. Li, Z.; Zha, X. Modulation Recognition Based on IQ-Eyes Diagrams and Deep Learning. In Proceedings of the IEEE 5th International Conference on Computer and Communications (ICCC), Chengdu, China, 6–9 December 2019; pp. 1570–1574. [CrossRef] 

8. LeCun, Y.; Boser, B.; Denker, J.S.; Henderson, D.; Howard, R.E.; Hubbard, W.; Jackel, L.D. Backpropagation Applied to Handwritten Zip Code Recognition. _Neural Comput._ **1989** , _1_ , 541–551. [CrossRef] 

9. O’Shea, T.; Corgan, J.; Clancy, T. Convolutional Radio Modulation Recognition Networks. _arXiv_ **2016** , arXiv:1602.04105. [CrossRef] 

10. Ramabadran, S.; Madhu Kumar, A.S.; Guohua, W.; Shang Kee, T. Blind Recognition of LDPC Code Parameters Over Erroneous Channel Conditions. _IET Signal Process._ **2019** , _13_ , 86–95. [CrossRef] 

11. Zhang, X.; Zhang, W. A Cascade Network for Blind Recognition of LDPC Codes. _Electronics_ **2023** , _12_ , 1979. [CrossRef] 

12. Major, B.; Fontijne, D.; Ansari, A.; Sukhavasi, R.T.; Gowaikar, R.; Hamilton, M.; Lee, S.; Grzechnik, S.; Subramanian, S. Vehicle Detection with Automotive Radar Using Deep Learning on Range-Azimuth-Doppler Tensors. In Proceedings of the 2019 IEEE/CVF International Conference on Computer Vision Workshop (ICCVW), Seoul, Republic of Korea, 27–28 October 2019; pp. 924–932.. [CrossRef] 

13. Pérez, R.; Schubert, F.; Rasshofer, R.; Biebl, E. Deep Learning Radar Object Detection and Classification for Urban Automotive Scenarios. In Proceedings of the 2019 Kleinheubach Conference, Miltenberg, Germany, 23–25 September 2019; pp. 1–4. 

14. Feintuch, S.; Permuter, H.H.; Bilik, I.; Tabrikian, J. Neural network-based multitarget detection within correlated heavy-tailed clutter. _IEEE Trans. Aerosp. Electron. Syst._ **2023** , _59_ , 5684–5698. 

15. Delamou, M.; Bazzi, A.; Chaf , M.; Amhoud, E.M. Deep learning-based estimation for multitarget radar detection. In Proceedings of the 2023 IEEE 97th Vehicular Technology Conference (VTC2023-Spring), Florence, Italy, 20–23 June 2023. 

https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

27 of 29 

16. Peng, Y.; Xiang, L.; Yang, K.; Jiang, F.; Wang, K.; Wu, D.O. SIMAC: A Semantic-Driven Integrated Multimodal Sensing and Communication Framework. _IEEE J. Sel. Areas Commun._ **2026** , _44_ , 673–688. [CrossRef] 

17. Cai, J.; Gan, F.; Cao, X.; Liu, W. Signal Modulation Classification Based on the Transformer Network. _IEEE Trans. Cogn. Commun. Netw._ **2022** , _8_ , 1348–1357. [CrossRef] 

18. Rashvand, N.; Witham, K.; Maldonado, G.; Katariya, V.; Prabhu, N.M.; Schirner, G.; Tabkhi, H. Enhancing Automatic Modulation Recognition for IoT Applications Using Transformers. _IoT_ **2024** , _5_ , 212–226. [CrossRef] 

19. Longi, K.; Pulkkinen, T.; Klami, A. Semi-Supervised Convolutional Neural Networks for Identifying Wi-Fi Interference Sources. In Proceedings of the Asian Conference on Machine Learning, Seoul, Republic of Korea, 15–17 November 2017; pp. 391–406. 

20. O’Shea, T.J.; Roy, T.; Clancy, T.C. Over-the-Air Deep Learning Based Radio Signal Classification. _IEEE J. Sel. Top. Signal Process._ **2018** , _12_ , 168–179. [CrossRef] 

21. Arjun, R.; Surekha, T.P. Over-the-Air Modulation Classification using Deep Learning in Fading Channels for Cognitive Radio. _Indian J. Sci. Technol._ **2021** , _14_ , 3360–3369. [CrossRef] 

22. Yashashwi, K.; Sethi, A.; Chaporkar, P. A Learnable Distortion Correction Module for Modulation Recognition. _IEEE Wirel. Commun. Lett._ **2019** , _8_ , 77–80. [CrossRef] 

23. Gu, H.; Wang, Y.; Hong, S.; Gui, G. Blind Channel Identification Aided Generalized Automatic Modulation Recognition Based on Deep Learning. _IEEE Access_ **2019** , _7_ , 110722–110729. [CrossRef] 

24. Rajendran, S.; Meert, W.; Giustiniano, D.; Lenders, V.; Pollin, S. Distributed Deep Learning Models for Wireless Signal Classification with Low-Cost Spectrum Sensors. _IEEE Trans. Cogn. Commun. Netw._ **2017** , _4_ , 433–445. [CrossRef] 

25. Kulin, M.; Kazaz, T.; Moerman, I.; De Poorter, E. End-to-End Learning from Spectrum Data: A Deep Learning Approach for Wireless Signal Identification in Spectrum Monitoring Applications. _IEEE Access_ **2018** , _6_ , 18484–18501. [CrossRef] 

26. Wang, T.; Yang, G.; Chen, P.; Xu, Z.; Jiang, M.; Ye, Q. A Survey of Applications of Deep Learning in Radio Signal Modulation Recognition. _Appl. Sci._ **2022** , _12_ , 12052. [CrossRef] 

27. Wan, C.; Zhang, Q. A Novel Dual-Component Radar-Signal Modulation Recognition Method Based on CNN-ST. _Appl. Sci._ **2024** , _14_ , 5499. [CrossRef] 

28. Hiremath, S.M.; Deshmukh, S.; Rakesh, R.; Patra, S.K. Blind Identification of Radio Access Techniques Based on Time-Frequency Analysis and Convolutional Neural Network. In Proceedings of the TENCON 2018-2018 IEEE Region 10 Conference, Jeju Island, Republic of Korea, 28–31 October 2018; pp. 1163–1167. 

29. Erpek, T.; O’Shea, T.; Sagduyu, Y.E.; Shi, Y.; Clancy, T.C. Deep Learning for Wireless Communications. _arXiv_ **2019** , arXiv:2005.06068. 

30. O’Shea, T.; Hoydis, J. An Introduction to Deep Learning for the Physical Layer. _IEEE Trans. Cogn. Commun. Netw._ **2017** , _3_ , 563–575. [CrossRef] 

31. Njima, W.; Bazzi, A.; Chaf , M. DNN-Based Indoor Localization Under Limited Dataset Using GANs and Semi-Supervised Learning. _IEEE Access_ **2022** , _10_ , 69896–69909. [CrossRef] 

32. Wang, Y.; Guo, J.; Li, H.; Li, L.; Wang, Z.; Wang, H. CNN-Based Modulation Classification in the Complicated Communication Channel. In Proceedings of the 2017 13th IEEE International Conference on Electronic Measurement & Instruments (ICEMI), Yangzhou, China, 20–22 October 2017; pp. 512–516. 

33. Zheng, S.; Qi, P.; Chen, S.; Yang, X. Fusion Methods for CNN-Based Automatic Modulation Classification. _IEEE Access_ **2019** , _7_ , 66496–66504. [CrossRef] 

34. Gao, L.; Zhang, X.; Gao, J.; You, S. Fusion Image Based Radar Signal Feature Extraction and Modulation Recognition. _IEEE Access_ **2019** , _7_ , 13135–13148. [CrossRef] 

35. Wu, H.; Li, Y.; Zhou, L.; Meng, J. Convolutional Neural Network and Multi-Feature Fusion for Automatic Modulation Classification. _Electron. Lett._ **2019** , _55_ , 895–897. [CrossRef] 

36. Zhang, Q.; Xu, Z.; Zhang, P. Modulation Recognition Using Wavelet-Assisted Convolutional Neural Network. In Proceedings of the 2018 IEEE International Conference on Advanced Technologies for Communications (ATC), Ho Chi Minh City, Vietnam, 14 October 2018; pp. 100–104. 

37. Zhang, F.; Luo, C.; Xu, J.; Luo, Y. An Efficient Deep Learning Model for Automatic Modulation Recognition Based on Parameter Estimation and Transformation. _IEEE Commun. Lett._ **2021** , _25_ , 3287–3290. [CrossRef] 

38. Peng, S.; Jiang, H.; Wang, H.; Alwageed, H.; Yao, Y.-D. Modulation classification using convolutional Neural Network based deep learning model. In Proceedings of the 2017 26th Wireless and Optical Communication Conference (WOCC), Newark, NJ, USA, 7–8 April 2017; pp. 1–5. [CrossRef] 

39. DeepSig Inc. “Datasets.” DeepSig. Available online: https://www.deepsig.ai/datasets/ (accessed on 28 March 2026). 

40. Abudeeb, M. “RML2016.10b Dataset,” _Kaggle_ . Available online: https://www.kaggle.com/datasets/marwanabudeeb/rml201610b (accessed on 28 March 2026). 

https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

28 of 29 

41. Tekbıyık, K.; Keçeci, C.; Ekti, A.R.; Görçin, A.; Kurt, G.K. “HisarMod: A New Challenging Modulated Signals Dataset.” IEEE DataPort. 2020. Available online: https://ieee-dataport.org/open-access/hisarmod-new-challenging-modulated-signals-dataset (accessed on 28 March 2026). 

42. West, N.E.; O’Shea, T. Deep Architectures for Modulation Recognition. In Proceedings of the 2017 IEEE International Symposium on Dynamic Spectrum Access Networks (DySPAN), Baltimore, MD, USA, 6–9 March 2017; pp. 1–6. 

43. Du, R.; Liu, F.; Xu, J.; Gao, F.; Hu, Z.; Zhang, A. D-GF-CNN Algorithm for Modulation Recognition. _Wirel. Pers. Commun._ **2022** , _124_ , 989–1010. [CrossRef] 

44. Zhang, M.; Diao, M.; Guo, L. Convolutional Neural Networks for Automatic Cognitive Radio Waveform Recognition. _IEEE Access_ **2017** , _5_ , 11074–11082. [CrossRef] 

45. Li, R.; Li, L.; Yang, S.; Li, S. Robust Automated VHF Modulation Recognition Based on Deep Convolutional Neural Networks. _IEEE Commun. Lett._ **2018** , _22_ , 946–949. [CrossRef] 

46. Wu, H.; Wang, Q.; Zhou, L.; Meng, J. VHF Radio Signal Modulation Classification Based on Convolution Neural Networks. _Matec Web Conf._ **2018** , _246_ , 03032. [CrossRef] 

47. Wang, Y.; Liu, M.; Yang, J.; Gui, G. Data-Driven Deep Learning for Automatic Modulation Recognition in Cognitive Radios. _IEEE Trans. Veh. Technol._ **2019** , _68_ , 4074–4077. [CrossRef] 

48. Ghanem, H.S.; Al-Makhlasawy, R.M.; El-Shafai, W.; Elsabrouty, M.; Hamed, H.F.; Salama, G.M.; El-Samie, F.E.A. Wireless Modulation Classification Based on Radon Transform and Convolutional Neural Networks. _J. Ambient. Intell. Humaniz. Comput._ **2023** , _14_ , 6263–6272. [CrossRef] 

49. Dileep, P.; Das, D.; Bora, P.K. Dense Layer Dropout Based CNN Architecture for Automatic Modulation Classification. In Proceedings of the 2020 National Conference on Communications (NCC), Kharagpur, India, 21–23 February 2020; pp. 1–5. 

50. Wang, Z.; Sun, D.; Gong, K.; Wang, W.; Sun, P. A Lightweight CNN Architecture for Automatic Modulation Classification. _Electronics_ **2021** , _10_ , 2679. [CrossRef] 

51. Shi, J.; Qi, L.; Li, K.; Lin, Y. Signal Modulation Recognition Method Based on Differential Privacy Federated Learning. _Wirel. Commun. Mob. Comput._ **2021** , _2021_ , 2537546. [CrossRef] 

52. Bhardwaj, S.; Kim, D.-H.; Kim, D.-S. Federated learning based modulation classification for multipath channels. _Parallel Comput._ **2024** , _120_ , 103083. [CrossRef] 

53. Hochreiter, S.; Schmidhuber, J. Long short-term memory. _Neural Comput._ **1997** , _9_ , 1735–1780. [CrossRef] 

54. Hong, D.; Zhang, Z.; Xu, X. Automatic Modulation Classification Using Recurrent Neural Networks. In Proceedings of the 2017 3rd IEEE International Conference on Computer and Communications (ICCC), Chengdu, China, 13–16 December 2017; pp. 695–700. 

55. Daldal, N.; Yıldırım, Ö.; Polat, K. Deep Long Short-Term Memory Networks-Based Automatic Recognition of Six Different Digital Modulation Types Under Varying Noise Conditions. _Neural Comput. Appl._ **2019** , _31_ , 1967–1981. [CrossRef] 

56. Vaswani, A.; Shazeer, N.; Parmar, N.; Uszkoreit, J.; Jones, L.; Gomez, A.N.; Kaiser, Ł.; Polosukhin, I. Attention Is All You Need. _Adv. Neural Inf. Process. Syst._ **2017** , _30_ , 6000–6010. 

57. Lin, S.; Zeng, Y.; Gong, Y. Learning of Time-Frequency Attention Mechanism for Automatic Modulation Recognition. _IEEE Wirel. Commun. Lett._ **2022** , _11_ , 707–711. [CrossRef] 

58. Yenduri, G.; Ramalingam, M.; Selvi, G.C.; Supriya, Y.; Srivastava, G.; Maddikunta, P.K.R.; Raj, G.D.; Jhaveri, R.H.; Prabadevi, B.; Wang, W.; et al. GPT (generative pre-trained transformer)—A comprehensive review on enabling technologies, potential applications, emerging challenges, and future directions. _IEEE Access_ **2024** , _12_ , 54608–54649. [CrossRef] 

59. Wei, W.; Zhu, C.; Hu, L.; Liu, P. Application of a Transfer Learning Model Combining CNN and Self-Attention Mechanism in Wireless Signal Recognition. _Sensors_ **2025** , _25_ , 4202. [CrossRef] [PubMed] [PubMed Central] 

60. Woo, S.; Park, J.; Lee, J.Y.; Kweon, I.S. CBAM: Convolutional Block Attention Module. In _Computer Vision—ECCV 2018: 15th European Conference, Munich, Germany, 8–14 September 2018_ ; Proceedings, Part VII; Springer: Berlin/Heidelberg, Germany, 2018; pp. 3–19. 

61. Khánh, H.; Doan, S.; Hoang, V.-P. Ensemble of Convolution Neural Networks for Improving Automatic Modulation Classification Performance. _J. Sci. Technol.—ICT Issue_ **2022** , _20_ , 25–32. [CrossRef] 

62. Ji, Z.; Wang, S.; Yang, K.; Zhang, Q.; Ye, P. Transfer Learning Guided Noise Reduction for Automatic Modulation Classification. _arXiv_ **2024** , arXiv:2411.08376. [CrossRef] 

63. Shi, F.; Hu, Z.; Yue, C.; Shen, Z. Combining Neural Networks for Modulation Recognition. _Digit. Signal Process._ **2022** , _120_ , 103264. [CrossRef] 

64. Zhang, W.T.; Cui, D.; Lou, S.T. Training Images Generation for CNN Based Automatic Modulation Classification. _IEEE Access_ **2021** , _9_ , 62916–62925. [CrossRef] 

65. Zhang, M.; Zeng, Y.; Han, Z.; Gong, Y. Automatic modulation recognition using deep learning architectures. In Proceedings of the 2018 IEEE 19th International Workshop on Signal Processing Advances in Wireless Communications (SPAWC), Kalamata, Greece, 25–28 June 2018; pp. 1–5. 

https://doi.org/10.3390/electronics15102163 

_Electronics_ **2026** , _15_ , 2163 

29 of 29 

66. Vaidyanathan, P.P. Multirate Digital Filters, Filter Banks, Polyphase Networks, and Applications. A Tutorial. _Proc. IEEE_ **1990** , _78_ , 56–93. [CrossRef] 

67. Sang, Y.; Li, L. Application of novel architectures for modulation recognition. In Proceedings of the 2018 IEEE Asia Pacific Conference on Circuits and Systems (APCCAS), Chengdu, China, 26–30 October 2018; pp. 159–162. 

**Disclaimer/Publisher’s Note:** The statements, opinions and data contained in all publications are solely those of the individual author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to people or property resulting from any ideas, methods, instructions or products referred to in the content. 

https://doi.org/10.3390/electronics15102163 

