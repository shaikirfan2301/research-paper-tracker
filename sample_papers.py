"""
Sample ML/AI research papers from arXiv to pre-populate the database.
Each entry has: title, abstract, authors, year, link, categories, tags.
"""

SAMPLE_PAPERS = [
    {
        "title": "Attention Is All You Need",
        "abstract": (
            "The dominant sequence transduction models are based on complex recurrent or convolutional neural networks "
            "that include an encoder and a decoder. The best performing models also connect the encoder and decoder "
            "through an attention mechanism. We propose a new simple network architecture, the Transformer, based solely "
            "on attention mechanisms, dispensing with recurrence and convolutions entirely. Experiments on two machine "
            "translation tasks show these models to be superior in quality while being more parallelizable and requiring "
            "significantly less time to train. Our model achieves 28.4 BLEU on the WMT 2014 English-to-German translation "
            "task, improving over the existing best results, including ensembles, by over 2 BLEU."
        ),
        "authors": "Vaswani, Shazeer, Parmar, Uszkoreit, Jones, Gomez, Kaiser, Polosukhin",
        "year": 2017,
        "link": "https://arxiv.org/abs/1706.03762",
        "categories": "Natural Language Processing, Deep Learning",
        "tags": "transformer, attention, seq2seq, machine translation",
    },
    {
        "title": "BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding",
        "abstract": (
            "We introduce a new language representation model called BERT, which stands for Bidirectional Encoder "
            "Representations from Transformers. Unlike recent language representation models, BERT is designed to pre-train "
            "deep bidirectional representations from unlabeled text by jointly conditioning on both left and right context "
            "in all layers. As a result, the pre-trained BERT model can be fine-tuned with just one additional output layer "
            "to create state-of-the-art models for a wide range of tasks, such as question answering and language inference, "
            "without substantial task-specific architecture modifications."
        ),
        "authors": "Devlin, Chang, Lee, Toutanova",
        "year": 2019,
        "link": "https://arxiv.org/abs/1810.04805",
        "categories": "Natural Language Processing, Representation Learning",
        "tags": "BERT, pre-training, NLP, language understanding, transformers",
    },
    {
        "title": "Deep Residual Learning for Image Recognition",
        "abstract": (
            "Deep neural networks are more difficult to train. We present a residual learning framework to ease the training "
            "of networks that are substantially deeper than those used previously. We explicitly reformulate the layers as "
            "learning residual functions with reference to the layer inputs, instead of learning unreferenced functions. "
            "We provide comprehensive empirical evidence showing that these residual networks are easier to optimize, and "
            "can gain accuracy from considerably increased depth. On the ImageNet dataset we evaluate residual nets with a "
            "depth of up to 152 layers—8× deeper than VGG nets but still having lower complexity."
        ),
        "authors": "He, Zhang, Ren, Sun",
        "year": 2016,
        "link": "https://arxiv.org/abs/1512.03385",
        "categories": "Computer Vision, Deep Learning",
        "tags": "ResNet, image recognition, residual learning, CNN",
    },
    {
        "title": "ImageNet Classification with Deep Convolutional Neural Networks",
        "abstract": (
            "We trained a large, deep convolutional neural network to classify the 1.2 million high-resolution images in "
            "the ImageNet LSVRC-2010 contest into the 1000 different classes. On the test data, we achieved top-1 and top-5 "
            "error rates of 37.5% and 17.0% which is considerably better than the previous state-of-the-art. The neural network, "
            "which has 60 million parameters and 650,000 neurons, consists of five convolutional layers, some of which are "
            "followed by max-pooling layers, and three fully-connected layers with a final 1000-way softmax."
        ),
        "authors": "Krizhevsky, Sutskever, Hinton",
        "year": 2012,
        "link": "https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html",
        "categories": "Computer Vision, Deep Learning",
        "tags": "AlexNet, CNN, image classification, ImageNet",
    },
    {
        "title": "Generative Adversarial Nets",
        "abstract": (
            "We propose a new framework for estimating generative models via an adversarial process, in which we simultaneously "
            "train two models: a generative model G that captures the data distribution, and a discriminative model D that "
            "estimates the probability that a sample came from the training data rather than G. The training procedure for G "
            "is to maximize the probability of D making a mistake. This framework corresponds to a minimax two-player game. "
            "In the space of arbitrary functions G and D, a unique solution exists, with G recovering the training data distribution "
            "and D equal to 1/2 everywhere."
        ),
        "authors": "Goodfellow, Pouget-Abadie, Mirza, Xu, Warde-Farley, Ozair, Courville, Bengio",
        "year": 2014,
        "link": "https://arxiv.org/abs/1406.2661",
        "categories": "Deep Learning, Generative Models",
        "tags": "GAN, generative models, adversarial training, unsupervised learning",
    },
    {
        "title": "Denoising Diffusion Probabilistic Models",
        "abstract": (
            "We present high quality image synthesis results using diffusion probabilistic models, a class of latent variable models "
            "inspired by considerations from nonequilibrium thermodynamics. Our best results are obtained by training on a "
            "weighted variational bound designed according to a novel connection between diffusion probabilistic models and "
            "denoising score matching with Langevin dynamics, and on a new architecture that amounts to a weighted "
            "combination of the U-Net architecture. We achieve a new state-of-the-art Inception score on unconditional CIFAR-10 "
            "and competitive FID scores."
        ),
        "authors": "Ho, Jain, Abbeel",
        "year": 2020,
        "link": "https://arxiv.org/abs/2006.11239",
        "categories": "Generative Models, Computer Vision",
        "tags": "diffusion models, DDPM, image generation, score matching",
    },
    {
        "title": "GPT-3: Language Models are Few-Shot Learners",
        "abstract": (
            "Recent work has demonstrated substantial gains on many NLP tasks and benchmarks by pre-training on a large corpus "
            "of text followed by fine-tuning on a specific task. While occasionally task-agnostic in architecture, these approaches "
            "still require task-specific fine-tuning datasets of thousands or tens of thousands of examples. By contrast, humans can "
            "perform a new language task from only a few examples or from simple instructions. Here we show that scaling up language "
            "models greatly improves task-agnostic, few-shot performance, sometimes even reaching competitiveness with prior "
            "state-of-the-art fine-tuning approaches."
        ),
        "authors": "Brown, Mann, Ryder, Subbiah, Kaplan, Dhariwal, Neelakantan, Shyam, Sastry, Askell, Agarwal, Arielher-Voss, Krueger, Henighan, Child, Ramesh, Ziegler, Wu, Winter, Hesse, Chen, Sigler, Litwin, Gray, Chess, Clark, Christopher, Berner, McCandlish, Radford, Sutskever, Amodei",
        "year": 2020,
        "link": "https://arxiv.org/abs/2005.14165",
        "categories": "Natural Language Processing, Large Language Models",
        "tags": "GPT-3, few-shot learning, language models, in-context learning, prompting",
    },
    {
        "title": "Llama 2: Open Foundation and Fine-Tuned Chat Models",
        "abstract": (
            "In this work, we develop and release Llama 2, a collection of pretrained and fine-tuned large language models (LLMs) "
            "ranging in scale from 7 billion to 70 billion parameters. Our fine-tuned LLMs, called Llama 2-Chat, are optimized for "
            "dialogue use cases. Our models outperform open-source chat models on most benchmarks we tested, and based on our "
            "human evaluations for helpfulness and safety, may be suitable substitutes for closed-source models. We provide a "
            "detailed description of our approach to fine-tuning and safety improvements of Llama 2-Chat in order to enable the "
            "community to build on our work and contribute to the responsible development of LLMs."
        ),
        "authors": "Touvron, Martin, Stone, Albert, Almahairi, Babaei, Bashlykov, Batra, Bhargava, Bhosale, Bikel, Blecher, Ferrer, Chen, Cucurull, Esiobu, Fernandes, Fu, Fuller, Gao, Goswami, Goyal, Hartshorn, Hosseini, Hou, Inan, Kardas, Kerkez, Kloubnn, Korenev, Koura, Lachaux, Lavril, Lee, Liskovich, Lu, Mao, Martinet, Mihaylov, Mishra, Molybog, Nie, Poulton, Reizenstein, Rungta, Saladi, Schelten, Silva, Smith, Subramanian, Tan, Tang, Williams, Kuan, Xu, Yan, Zarov, Zhang, Fan, Kambadur, Narang, Rodriguez, Stojnic, Edunov, Scialom",
        "year": 2023,
        "link": "https://arxiv.org/abs/2307.09288",
        "categories": "Large Language Models, Natural Language Processing",
        "tags": "Llama 2, open source LLM, chat models, alignment, RLHF",
    },
    {
        "title": "LoRA: Low-Rank Adaptation of Large Language Models",
        "abstract": (
            "The dominant paradigm in natural language processing is pre-training on a large text corpus followed by fine-tuning "
            "on a downstream task. As models grow larger, storing and deploying fine-tuned models becomes prohibitively expensive. "
            "We propose Low-Rank Adaptation, or LoRA, which freezes the pre-trained model weights and injects trainable rank "
            "decomposition matrices into each layer of the Transformer architecture, greatly reducing the number of trainable "
            "parameters for downstream tasks. Compared to GPT-3 175B fine-tuned with Adam, LoRA can reduce the number of "
            "trainable parameters by 10,000× and the GPU memory requirement by 3×."
        ),
        "authors": "Hu, Shen, Wallis, Allen-Zhu, Li, Wang, Ma, Chen",
        "year": 2021,
        "link": "https://arxiv.org/abs/2106.09685",
        "categories": "Large Language Models, Efficient Training",
        "tags": "LoRA, parameter-efficient fine-tuning, adapters, PEFT",
    },
    {
        "title": "Adam: A Method for Stochastic Optimization",
        "abstract": (
            "We introduce Adam, an algorithm for first-order gradient-based optimization of stochastic objective functions, based on "
            "adaptive estimates of lower-order moments. The method is straightforward to implement, is computationally efficient, "
            "has little memory requirements, is invariant to diagonal rescaling of the gradients, and is well suited for problems that "
            "are large in terms of data and/or parameters. The method is also appropriate for non-stationary objectives and problems "
            "with very noisy and/or sparse gradients. We analyze the theoretical convergence properties of the algorithm and provide "
            "a regret bound on the convergence rate that is comparable to the best known results."
        ),
        "authors": "Kingma, Ba",
        "year": 2015,
        "link": "https://arxiv.org/abs/1412.6980",
        "categories": "Optimization, Deep Learning",
        "tags": "Adam, optimizer, stochastic gradient descent, adaptive learning rate",
    },
    {
        "title": "Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift",
        "abstract": (
            "Training Deep Neural Networks is complicated by the fact that the distribution of each layer's inputs changes during "
            "training, as the parameters of the previous layers change. This slows down the training by requiring lower learning rates "
            "and careful parameter initialization, and makes it notoriously hard to train models with saturating nonlinearities. We "
            "refer to this phenomenon as internal covariate shift, and address the problem by normalizing layer inputs. Our method "
            "draws its strength from making normalization a part of the model architecture and performing the normalization for each "
            "training mini-batch."
        ),
        "authors": "Ioffe, Szegedy",
        "year": 2015,
        "link": "https://arxiv.org/abs/1502.03167",
        "categories": "Deep Learning, Optimization",
        "tags": "batch normalization, training acceleration, internal covariate shift, CNN",
    },
    {
        "title": "Dropout: A Simple Way to Prevent Neural Networks from Overfitting",
        "abstract": (
            "Deep neural networks with a large number of parameters are very powerful machine learning systems. However, overfitting "
            "is a serious problem in such networks. Dropout is a technique for addressing this problem. The key idea is to randomly "
            "drop units (along with their connections) from the neural network during training. This prevents units from co-adapting "
            "too much. During training, dropout samples from an exponential number of different 'thinned' networks. At test time, it is "
            "easy to approximate the effect of averaging the predictions of all these thinned networks by simply using a single "
            "unthinned network that has smaller weights."
        ),
        "authors": "Srivastava, Hinton, Krizhevsky, Sutskever, Salakhutdinov",
        "year": 2014,
        "link": "https://jmlr.org/papers/volume15/srivastava14a/srivastava14a.pdf",
        "categories": "Deep Learning, Regularization",
        "tags": "dropout, regularization, overfitting, neural networks",
    },
    {
        "title": "Variational Autoencoder",
        "abstract": (
            "How can we perform efficient approximate inference and learning with directed probabilistic models whose continuous "
            "latent variables and/or parameters have intractable posterior distributions? We introduce a stochastic variational "
            "inference and learning algorithm that scales to large datasets and, under some mild differentiability conditions, even "
            "works in the intractable case. Our contributions include an auto-encoding variational Bayes algorithm for efficient "
            "inference and learning with directed probabilistic models. The method uses a reparameterization trick to obtain an "
            "unbiased estimator of the lower bound on the marginal likelihood."
        ),
        "authors": "Kingma, Welling",
        "year": 2014,
        "link": "https://arxiv.org/abs/1312.6114",
        "categories": "Generative Models, Deep Learning",
        "tags": "VAE, variational inference, autoencoder, generative models, latent variables",
    },
    {
        "title": "Neural Machine Translation by Jointly Learning to Align and Translate",
        "abstract": (
            "Neural machine translation is a recently proposed approach to machine translation. Unlike the traditional statistical "
            "machine translation, the neural machine translation aims at building a single neural network that can be jointly tuned "
            "to maximize the translation performance. The models proposed recently for neural machine translation often belong to a "
            "family of encoder–decoders and encode a source sentence into a fixed-length vector from which a decoder generates a "
            "translation. In this paper, we conjecture that the use of a fixed-length context vector is a bottleneck in improving the "
            "performance of this basic encoder–decoder architecture, and propose to extend this by allowing a model to automatically "
            "search for parts of a source sentence that are relevant to predicting a target word, without having to form these parts "
            "as a hard segment explicitly."
        ),
        "authors": "Bahdanau, Cho, Bengio",
        "year": 2015,
        "link": "https://arxiv.org/abs/1409.0473",
        "categories": "Natural Language Processing, Machine Translation",
        "tags": "attention, sequence-to-sequence, machine translation, neural MT, alignment",
    },
    {
        "title": "Neural Ordinary Differential Equations",
        "abstract": (
            "We introduce a new family of deep neural network models. Instead of specifying a discrete sequence of hidden layers, "
            "we parameterize the derivative of the hidden state using a neural network. The output of the network is computed using a "
            "black-box differential equation solver. These continuous-depth models have constant memory cost, adapt their evaluation "
            "strategy to each input, and can explicitly trade numerical precision for speed. We demonstrate these properties in "
            "continuous-depth residual networks and continuous-time latent variable models. We also construct continuous normalizing "
            "flows, a generative model that can be trained by maximum likelihood, without partitioning or ordering the data dimensions."
        ),
        "authors": "Chen, Rubanova, Bettencourt, Duvenaud",
        "year": 2018,
        "link": "https://arxiv.org/abs/1806.07366",
        "categories": "Deep Learning, Continuous Models",
        "tags": "Neural ODE, continuous networks, differential equations, normalizing flows",
    },
    {
        "title": "Deep Reinforcement Learning for Robotic Manipulation",
        "abstract": (
            "We present a case study of using deep reinforcement learning for robotic manipulation. We demonstrate that a deep "
            "Q-network trained end-to-end from pixels can learn effective policies for complex manipulation tasks in simulation. "
            "We transfer these policies to the real robot using domain randomization, which involves randomizing the dynamics and "
            "appearance of the simulation during training. The learned policies successfully grasp novel objects in the real world. "
            "Our results show that deep RL with domain randomization can bridge the reality gap for vision-based robotic control."
        ),
        "authors": "Tobin, Fong, Ray, Schneider, Zaremba, Abbeel",
        "year": 2017,
        "link": "https://arxiv.org/abs/1703.06907",
        "categories": "Reinforcement Learning, Robotics",
        "tags": "deep RL, robotics, manipulation, domain randomization, sim-to-real",
    },
    {
        "title": "Proximal Policy Optimization Algorithms",
        "abstract": (
            "We propose a new family of policy gradient methods for reinforcement learning, which alternate between sampling data "
            "through interaction with the environment, and optimizing a surrogate objective function using stochastic gradient "
            "ascent. Whereas standard policy gradient methods perform one gradient update per data sample, we propose a novel "
            "objective function that enables multiple epochs of minibatch updates. The new methods, which we call proximal "
            "policy optimization (PPO), have some of the benefits of trust region methods but are much simpler to implement, more "
            "general, and have better sample complexity. We test PPO on a collection of benchmark tasks, including simulated robotic "
            "locomotion and Atari game playing, and show that it outperforms previous methods."
        ),
        "authors": "Schulman, Wolski, Dhariwal, Radford, Klimov",
        "year": 2017,
        "link": "https://arxiv.org/abs/1707.06347",
        "categories": "Reinforcement Learning, Optimization",
        "tags": "PPO, policy gradient, trust region, reinforcement learning, on-policy",
    },
    {
        "title": "Mastering the Game of Go with Deep Neural Networks and Tree Search",
        "abstract": (
            "The game of Go has long been viewed as the most challenging of classic games for artificial intelligence owing to its "
            "enormous search space and the difficulty of evaluating board positions and moves. Here we introduce a new approach to "
            "the game of Go that uses value networks to evaluate board positions and policy networks to select moves. These deep "
            "neural networks are trained by a novel combination of supervised learning from human expert games, and reinforcement "
            "learning from games of self-play. We also introduce a new search algorithm that combines Monte Carlo simulation with "
            "value and policy networks."
        ),
        "authors": "Silver, Huang, Maddison, Guez, Sifre, van den Driessche, Schrittwieser, Antonoglou, Panneershelvam, Lanctot, Dieleman, Grewe, Nham, Kalchbrenner, Sutskever, Lillicrap, Leach, Kavukcuoglu, Graepel, Hassabis",
        "year": 2016,
        "link": "https://www.nature.com/articles/nature16961",
        "categories": "Reinforcement Learning, Game Playing",
        "tags": "AlphaGo, MCTS, deep RL, Go, self-play",
    },
    {
        "title": "Mastering Chess and Shogi by Self-Play with a General Reinforcement Learning Algorithm",
        "abstract": (
            "The game of chess is the most widely-studied domain in the history of artificial intelligence. The strongest programs "
            "are based on a combination of sophisticated search techniques, domain-specific adaptations, and handcrafted evaluation "
            "functions that have been refined by human experts over several decades. In contrast, the AlphaGo Zero algorithm "
            "achieved superhuman performance in the game of Go, by training a neural network using reinforcement learning from "
            "games of self-play. In this paper, we generalize this approach into a single AlphaZero algorithm that can achieve, "
            "tabula rasa, superhuman performance in many challenging domains."
        ),
        "authors": "Silver, Hubert, Schrittwieser, Antonoglou, Lai, Guez, Lanctot, Sifre, Kumaran, Graepel, Lillicrap, Simonyan, Hassabis",
        "year": 2017,
        "link": "https://arxiv.org/abs/1712.01815",
        "categories": "Reinforcement Learning, Game Playing",
        "tags": "AlphaZero, self-play, chess, shogi, deep RL",
    },
    {
        "title": "A Simple and Effective Approach for Task-Specific Pre-training of Language Models",
        "abstract": (
            "Pre-trained language models such as BERT have achieved strong performance on a range of NLP tasks by training on large "
            "amounts of unsupervised text data. However, the pre-training tasks are typically task-agnostic, which means the model "
            "must then be fine-tuned on labeled task-specific data. In this work, we propose a simple and effective approach for "
            "task-specific pre-training of language models, where we first continue pre-training the model on unlabeled task-relevant "
            "data before fine-tuning on labeled data. We show that this approach leads to significant improvements on several "
            "benchmark tasks, including sentiment analysis and question answering."
        ),
        "authors": "Gururangan, Marasović, Swayamdipta, Lo, Beltagy, Downey, Smith",
        "year": 2020,
        "link": "https://arxiv.org/abs/2009.00031",
        "categories": "Natural Language Processing, Pre-training",
        "tags": "task-specific pre-training, domain adaptation, BERT, NLP",
    },
    {
        "title": "Training Language Models to Follow Instructions with Human Feedback",
        "abstract": (
            "Making language models bigger does not inherently make them better at following a user's intent. For example, large "
            "language models can generate outputs that are untruthful, toxic, or simply not helpful to the user. In this paper, we "
            "show an avenue for aligning language models with user intent on a wide range of tasks by fine-tuning with human "
            "feedback. Starting with a set of labeler-written prompts and demonstrations, we collect a dataset of labeler rankings "
            "of model outputs. We then fine-tune the model using reinforcement learning from human feedback (RLHF) to optimize "
            "a reward model. The resulting models, which we call InstructGPT, are better at following instructions than GPT-3."
        ),
        "authors": "Ouyang, Wu, Jiang, Almeida, Wainwright, Mishkin, Zhang, Agarwal, Slama, Ray, Schulman, Hilton, Kelton, Miller, Simens, Askell, Welinder, Christiano, Leike, Lowe",
        "year": 2022,
        "link": "https://arxiv.org/abs/2203.02155",
        "categories": "Natural Language Processing, Alignment",
        "tags": "RLHF, instruction following, GPT, alignment, human feedback",
    },
    {
        "title": "Vision Transformers (ViT): An Image is Worth 16x16 Words",
        "abstract": (
            "While the Transformer architecture has become the de-facto standard for natural language processing tasks, its "
            "applications to computer vision remain limited. In vision, attention is either applied in conjunction with convolutional "
            "networks, or used to replace certain components of convolutional networks while keeping their overall structure in place. "
            "We show that this reliance on CNNs is not necessary and a pure transformer applied directly to sequences of image "
            "patches can perform very well on image classification tasks. When pre-trained on large amounts of data and transferred "
            "to multiple mid-sized or small image recognition benchmarks, Vision Transformer (ViT) attains excellent results."
        ),
        "authors": "Dosovitskiy, Beyer, Kolesnikov, Weissenborn, Zhai, Unterthiner, Dehghani, Minderer, Heigold, Gelly, Uszkoreit, Houlsby",
        "year": 2021,
        "link": "https://arxiv.org/abs/2010.11929",
        "categories": "Computer Vision, Deep Learning",
        "tags": "Vision Transformer, ViT, image classification, attention, patches",
    },
    {
        "title": "Masked Autoencoders Are Scalable Vision Learners",
        "abstract": (
            "This paper shows that masked autoencoders (MAE) are scalable self-supervised learners for computer vision. Our MAE "
            "approach is simple: we mask random patches of the input image and reconstruct the missing pixels. It is based on two "
            "core designs. First, we develop an asymmetric encoder-decoder architecture, with an encoder that operates only on the "
            "visible patch subset (without mask tokens), along with a lightweight decoder that reconstructs the original image from "
            "the latent representation and mask tokens. Second, we find that masking a high proportion of the input image, e.g., 75%, "
            "yields a nontrivial and meaningful self-supervisory task."
        ),
        "authors": "He, Chen, Xie, Li, Dollár, Girshick",
        "year": 2022,
        "link": "https://arxiv.org/abs/2111.06377",
        "categories": "Computer Vision, Self-Supervised Learning",
        "tags": "MAE, masked autoencoder, self-supervised learning, vision, pre-training",
    },
    {
        "title": "Segment Anything",
        "abstract": (
            "We introduce the Segment Anything (SA) project: a new task, model, and dataset for image segmentation. Using our "
            "efficiently designed model in a data collection loop, we built the largest segmentation dataset to date (by far), with "
            "over 1 billion masks on 11 million licensed and privacy-respecting images. The model is designed and trained to be "
            "promptable, so it can transfer zero-shot to new image distributions and tasks. We evaluate its capabilities on numerous "
            "tasks and find that its zero-shot performance is impressive—often competitive with or even superior to prior fully "
            "supervised results."
        ),
        "authors": "Kirillov, Mintun, Ravi, Mao, Rolland, Gustafson, Xiao, Whitehead, Berg, Lo, Dollár, Girshick",
        "year": 2023,
        "link": "https://arxiv.org/abs/2304.02643",
        "categories": "Computer Vision, Segmentation",
        "tags": "SAM, segmentation, promptable models, zero-shot, computer vision",
    },
    {
        "title": "Constitutional AI: Harmlessness from AI Feedback",
        "abstract": (
            "As AI systems become more capable, we would like to enlist their help to supervise other AIs. We experiment with "
            "methods for training a harmless AI assistant through self-improvement, without any human labels identifying harmful "
            "outputs. The only human oversight is provided through a list of rules or principles, and so we call our method "
            "Constitutional AI. The training process involves two stages: first, supervised learning in which the model critiques "
            "and revises its own responses according to a set of principles, and second, reinforcement learning from AI feedback "
            "(RLAIF), where the AI evaluates which of two responses is better according to the constitutional principles."
        ),
        "authors": "Bai, Kadavath, Kundu, Askell, Kernion, Jones, Chen, Goldie, Mirhoseini, McKinnon, Chen, Elhage, Ramesh, Clark, Olsson, Hernandez, DasSarma, Tran, Kerr, Mueller, Ladish, Landau, Ndousse, Lukosuite, Lovitt, Sellitto, Ibrahim, Austin, Rae, Dao, Lambert, Ravichander, Hsieh, Ritter, Ouyang, Brown, Kaplan, Amodei, Christiano, Harris, McCandlish",
        "year": 2022,
        "link": "https://arxiv.org/abs/2212.08073",
        "categories": "AI Safety, Alignment",
        "tags": "Constitutional AI, AI safety, RLAIF, harmlessness, self-improvement",
    },
    {
        "title": "Scaling Laws for Neural Language Models",
        "abstract": (
            "We study empirical scaling laws for language model performance on the cross-entropy loss. The loss scales as a power-law "
            "in model size, dataset size, and the amount of compute used for training, with some trends spanning more than seven "
            "orders of magnitude. Other architectural details such as width vs. depth have minimal effects within a wide range. "
            "Simple equations govern the dependence of overfitting on model and dataset size and the dependence of training speed "
            "on model size. These relationships allow us to determine the optimal allocation of a fixed compute budget. We test "
            "these predictions by training a 1.5B parameter model on a new large-scale dataset and find that it outperforms GPT-2."
        ),
        "authors": "Kaplan, McCandlish, Henighan, Brown, Chess, Child, Gray, Radford, Wu, Amodei",
        "year": 2020,
        "link": "https://arxiv.org/abs/2001.08361",
        "categories": "Large Language Models, Scaling",
        "tags": "scaling laws, compute-optimal training, language models, power laws",
    },
    {
        "title": "A ConvNet for the 2020s",
        "abstract": (
            "The roaring twenties of visual recognition began with the introduction of Vision Transformers (ViTs), which quickly "
            "replaced ConvNets as the state-of-the-art image classification model. On the other hand, the generic ViT backbone has "
            "its own limitations in terms of architecture design and optimization, particularly when applied to downstream tasks. "
            "In this work, we gradually 'modernize' a standard ResNet toward the design of a vision Transformer, and discover "
            "several key components that contribute to the performance difference along the way. The outcome of this exploration "
            "is a pure ConvNet model termed ConvNeXt. Constructed entirely from standard ConvNet modules, ConvNeXt competes "
            "favorably with Transformers across multiple benchmarks."
        ),
        "authors": "Liu, Mao, Wu, Feichtenhofer, Darrell, Xie",
        "year": 2022,
        "link": "https://arxiv.org/abs/2201.03545",
        "categories": "Computer Vision, Deep Learning",
        "tags": "ConvNeXt, CNN, vision transformer, architecture, image classification",
    },
    {
        "title": "FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness",
        "abstract": (
            "Transformers are slow and memory-hungry on long sequences, since the time and memory complexity of self-attention are "
            "quadratic in sequence length. Approximate attention methods have sought to reduce this complexity, but often do not "
            "achieve wall-clock speedup. We argue that a missing principle is making attention algorithms IO-aware—accounting for "
            "reads and writes between levels of fast and slow memory. We propose FlashAttention, an IO-aware exact attention "
            "algorithm that uses tiling to reduce the number of memory reads/writes between GPU high bandwidth memory (HBM) and "
            "GPU on-chip SRAM. FlashAttention is 2-4× faster than standard attention and enables models to use longer context."
        ),
        "authors": "Dao, Fu, Ermon, Rudra, Ré",
        "year": 2022,
        "link": "https://arxiv.org/abs/2205.14135",
        "categories": "Deep Learning, Efficiency",
        "tags": "FlashAttention, efficient attention, transformer, GPU optimization, memory",
    },
    {
        "title": "InstructGPT: Training Language Models to Follow Instructions with Human Feedback",
        "abstract": (
            "Large language models (LLMs) can be coaxed to perform desired tasks by framing them as text-completion problems. "
            "However, these models can express unintended behaviors, such as making up facts, generating biased or toxic text, "
            "or simply not following user intent. We show that fine-tuning with human feedback is an effective way to align "
            "language model behavior with the intent of human operators. We collect a dataset of human demonstrations and "
            "rankings of model outputs, and use this data to fine-tune GPT-3 using supervised fine-tuning and reinforcement "
            "learning from human feedback (RLHF)."
        ),
        "authors": "Ouyang, Wu, Jiang, Almeida, Wainwright, Mishkin, Zhang, Agarwal, Slama, Ray, Schulman, Hilton, Kelton, Miller, Simens, Askell, Welinder, Christiano, Leike, Lowe",
        "year": 2022,
        "link": "https://arxiv.org/abs/2203.02155",
        "categories": "Natural Language Processing, Alignment",
        "tags": "InstructGPT, instruction tuning, RLHF, GPT, alignment",
    },
    {
        "title": "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models",
        "abstract": (
            "We explore how generating a chain of thought—a series of intermediate reasoning steps—significantly improves the "
            "ability of large language models to perform complex reasoning. In particular, we show how such reasoning abilities "
            "emerge naturally in sufficiently large language models via a simple method called chain-of-thought prompting, where "
            "a few chain of thought demonstrations are provided as exemplars in prompting. Experiments on three large language "
            "models show that chain-of-thought prompting outperforms standard prompting on a range of arithmetic, commonsense, "
            "and symbolic reasoning tasks."
        ),
        "authors": "Wei, Wang, Schuurmans, Bosma, ichter, Xia, Chi, Le, Zhou",
        "year": 2022,
        "link": "https://arxiv.org/abs/2201.11903",
        "categories": "Natural Language Processing, Reasoning",
        "tags": "chain-of-thought, prompting, reasoning, LLM, few-shot",
    },
    {
        "title": "Direct Preference Optimization: Your Language Model is Secretly a Reward Model",
        "abstract": (
            "While large-scale language models have shown impressive performance across many NLP tasks, aligning them with "
            "human preferences remains an open challenge. Reinforcement learning from human feedback (RLHF) is the dominant "
            "approach, but it is complex, involving training a reward model and then optimizing the language model policy using "
            "proximal policy optimization (PPO). We propose Direct Preference Optimization (DPO), a simpler alternative that "
            "directly optimizes the language model to satisfy human preferences, without explicit reward modeling or reinforcement "
            "learning. DPO is as effective as PPO-based RLHF while being much simpler to implement and train."
        ),
        "authors": "Rafailov, Sharma, Mitchell, Ermon, Manning, Finn",
        "year": 2023,
        "link": "https://arxiv.org/abs/2305.18290",
        "categories": "Natural Language Processing, Alignment",
        "tags": "DPO, preference optimization, alignment, RLHF alternative, LLM training",
    },
    {
        "title": "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks",
        "abstract": (
            "Large pre-trained language models have been shown to store factual knowledge in their parameters, and achieve "
            "state-of-the-art results when fine-tuned on downstream NLP tasks. However, their ability to access and precisely "
            "manipulate knowledge is still limited, and hence on knowledge-intensive tasks, their performance lags behind "
            "task-specific architectures. Additionally, providing provenance for their decisions and updating their world "
            "knowledge remain open research problems. Pre-trained models with a differentiable access mechanism to explicit "
            "non-parametric memory can overcome this issue, but have so far only been investigated for extractive downstream "
            "tasks. We explore a general-purpose fine-tuning recipe for retrieval-augmented generation (RAG)."
        ),
        "authors": "Lewis, Perez, Piktus, Petroni, Karpukhin, Goyal, Küttler, Lewis, Yih, Rocktäschel, Riedel, Kiela",
        "year": 2020,
        "link": "https://arxiv.org/abs/2005.11401",
        "categories": "Natural Language Processing, Information Retrieval",
        "tags": "RAG, retrieval-augmented generation, knowledge, NLP, memory",
    },
    {
        "title": "Graph Attention Networks",
        "abstract": (
            "We present graph attention networks (GATs), novel neural network architectures that operate on graph-structured "
            "data, leveraging masked self-attentional layers to address the shortcomings of prior methods based on graph "
            "convolutions or their approximations. By stacking layers in which nodes are able to attend over their neighborhoods' "
            "features, we enable (implicitly) specifying different weights to different nodes in a neighborhood, without requiring "
            "any kind of costly matrix operation (such as inversion) or depending on knowing the graph structure upfront. In this "
            "way, GATs address several key challenges of spectral-based graph neural networks simultaneously, making the model "
            "readily applicable to inductive as well as transductive problems."
        ),
        "authors": "Veličković, Cucurull, Casanova, Romero, Liò, Bengio",
        "year": 2018,
        "link": "https://arxiv.org/abs/1710.10903",
        "categories": "Graph Neural Networks, Deep Learning",
        "tags": "GAT, graph attention, graph neural networks, attention mechanism, inductive learning",
    },
]