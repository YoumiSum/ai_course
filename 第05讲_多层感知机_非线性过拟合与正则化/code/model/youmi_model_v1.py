from pathlib import Path

import torch
import torch.nn as nn


class YoumiModelV1(nn.Module):
    def __init__(self, vocab_size, hidden1=512, hidden2=256, n_classes=2, dropout=0.7):     # 实验：dropout=0.1、0.7
        super().__init__()
        self.fc1 = nn.Linear(vocab_size, hidden1)
        self.fc2 = nn.Linear(hidden1, hidden2)
        self.fc3 = nn.Linear(hidden2, n_classes)

        self.dropout = nn.Dropout(dropout)

    def forward(self, x):
        h = self.fc1(x)
        h = torch.tanh(h)
        h = self.dropout(h)

        h = self.fc2(h)
        h = torch.tanh(h)
        h = self.dropout(h)

        h = self.fc3(h)
        return h
    

def save_model(model, path: Path):
    torch.save(model.state_dict(), path)

def load_model(model, path: Path):
    model.load_state_dict(torch.load(path))
