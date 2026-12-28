<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Muh-7/Muh-7/main/assets/hero-dark.svg">
  <img alt="A word search grid. The found words are Muhammad, Alsehoum, vision, Python, OpenCV, tracking and genomics." src="https://raw.githubusercontent.com/Muh-7/Muh-7/main/assets/hero-light.svg" width="100%">
</picture>

I'm **Muhammad Alsehoum**, an AI engineer. I build software that reads images, video and DNA, mostly in Python.

[LinkedIn](https://www.linkedin.com/in/muhammad-alsehoum-7ab688294) · [Email](mailto:muhammad.alsehoum2000@gmail.com) · [All repositories](https://github.com/Muh-7?tab=repositories)

<br>

## [AR Word Search Solver](https://github.com/Muh-7/ar-wordsearch)

<a href="https://github.com/Muh-7/ar-wordsearch"><img alt="Colored lines stay on the words while a simulated sheet moves and a hand covers part of it" src="https://raw.githubusercontent.com/Muh-7/Muh-7/main/assets/wordsearch.gif" width="100%"></a>

Point a camera at a printed word search and it draws a line over every word, even while the paper moves. It uses OpenCV and NumPy only, with no machine learning. On simulated sheets it reads 98.8% of letters and runs at 55 FPS or more. This was a university project, built with help from an AI assistant.

<br>

## [Sign Language Recognition](https://github.com/Muh-7/Sign_Language_Recognition)

<a href="https://github.com/Muh-7/Sign_Language_Recognition"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Muh-7/Muh-7/main/assets/hands-dark.svg">
  <img alt="Hand silhouettes from the dataset for the signs zero to ten" src="https://raw.githubusercontent.com/Muh-7/Muh-7/main/assets/hands-light.svg" width="100%">
</picture></a>

Recognizes the signs for 0 to 10 from a webcam. I recorded the 11,000 training images myself, with both hands, and trained MobileNetV3 on them. The silhouettes above come from the dataset.

<br>

## [DNA Mutation Analyzer](https://github.com/Muh-7/dna-mutation-analyzer)

<a href="https://github.com/Muh-7/dna-mutation-analyzer"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Muh-7/Muh-7/main/assets/dna-dark.svg">
  <img alt="A reference and a mutated DNA sequence that differ in one base, A to C" src="https://raw.githubusercontent.com/Muh-7/Muh-7/main/assets/dna-light.svg" width="100%">
</picture></a>

Compares a normal DNA sequence with a mutated one, finds the changed base, and predicts what it may affect: gene expression, splicing and transcription-factor binding. It combines GENCODE, AlphaGenome, JASPAR and FIMO behind a Gradio interface. The example above is from the APOL4 gene. For research and education, not diagnosis.

<br>

## [Traffic Speed Analytics](https://github.com/Muh-7/Traffic-Speed-Analytics)

<a href="https://github.com/Muh-7/Traffic-Speed-Analytics"><img alt="Cars on a city road, each detected and outlined by the model" src="https://raw.githubusercontent.com/Muh-7/Muh-7/main/assets/traffic.gif" width="100%"></a>

Detects and tracks vehicles with YOLOv8 and ByteTrack, then estimates each one's speed from the time it takes to cross between two lines. It reports vehicle count, average speed and congestion.

<br>

## Also

[AlsehoumMiniNN](https://github.com/Muh-7/Alsehoum-Neural-Network-FrameWork-From-Scratch) is a small neural network framework written from scratch in NumPy: dense layers, backpropagation, and the SGD, Momentum and Adam optimizers.

I'm now working on what comes after training: reproducible workflows, deployment and monitoring.
