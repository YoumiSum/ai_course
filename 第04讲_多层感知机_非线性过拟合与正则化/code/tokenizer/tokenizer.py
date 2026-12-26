import json
from pathlib import Path

import torch


class Tokenizer:
    def __init__(self, json_path: Path):
        with open(json_path, 'r', encoding="utf-8") as f:
            self.vocab = json.load(f)
        self.vocab_size = len(self.vocab)

    def tokenizer(self, text):
        input_token = torch.zeros(len(self.vocab))
        for word, idx in self.vocab.items():
            if word in text:
                input_token[idx] = 1

        return input_token

