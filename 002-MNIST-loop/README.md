# MNIST Training Loop

> [!NOTE]
> [ THIS DOCUMENT IS NOT AI GENERATED ] \
> [ THIS CODE IS NOT AI GENERATED ]

A basic MNIST training loop used to recognize digits. Modified off the [PyTorch Quickstart](https://docs.pytorch.org/tutorials/beginner/basics/quickstart_tutorial.html), with my own custom implementations.

## Running

We run the jupyter notebook on Google Colab GPU T4 using the Colab plugin for VSCode.

To run it, simply open the notebook in your environment of choice and "Run All." All dependencies are downloaded automatically.

## Methods

This is a neural network trained to recognize handwritten digits from the MNIST training and testing datasets.

- We use the standard layer dimensions of 784 -> 128 -> 10, with ReLU activation on the hidden layer, and no output activation.
- In training, we shuffle the data, and batch it in sizes of 64.
- `nn.Linear` is not used; The forward pass is custom built
- We use 5 epochs of training

## Results

Below are the average train loss per epoch, and the test accuracy after each epoch. Our final test accuracy is 97.6%.

![Results graph of accuracy and loss](./img/results.png)
