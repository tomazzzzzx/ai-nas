# Ai Nas

Neural Architecture Search framework using Bayesian optimization.

## Features
- Bayesian optimization with Gaussian Processes
- Weight-sharing NAS for efficient search
- Hardware-aware latency prediction
- Multi-objective Pareto search

## Search Spaces
- DARTS cell-based search
- MobileNet-style depthwise separable
- Transformer block search

## Results
| Dataset | Accuracy | Search Time | GPU Hours |
|---------|----------|-------------|-----------|
| CIFAR-10 | 97.3% | 12h | 8 GPU-h |
| ImageNet | 76.1% | 48h | 32 GPU-h |

## License
MIT
