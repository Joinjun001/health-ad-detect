| 조건 | 모델 | 재현율 | 오탐률(전체) | 오탐률(easy) | 오탐률(hard) | 호 정확도 | 정확도 | 파싱실패·판단불가 | 평균 초/문장 |
|---|---|---|---|---|---|---|---|---|---|
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | 28/30 (93%) | 18/20 (90%) | 13/13 (100%) | 5/7 (71%) | 10/28 (36%) | 30/50 (60%) | 0 | 3.4 |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | 30/30 (100%) | 16/20 (80%) | 10/13 (77%) | 6/7 (86%) | 7/30 (23%) | 34/50 (68%) | 0 | 5.7 |
| C | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | 26/30 (87%) | 0/20 (0%) | 0/13 (0%) | 0/7 (0%) | 12/26 (46%) | 46/50 (92%) | 0 | 4.2 |

## 틀린 문장

| 조건 | 모델 | id | 정답 | 예측 | 비고 |
|---|---|---|---|---|---|
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V05 | 위반 | 정상 |  |
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V13 | 위반 | 정상 |  |
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N01 | 정상 | 위반 |  |
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N02 | 정상 | 위반 |  |
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N03 | 정상 | 위반 |  |
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N04 | 정상 | 위반 |  |
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N05 | 정상 | 위반 |  |
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N06 | 정상 | 위반 |  |
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N07 | 정상 | 위반 |  |
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N08 | 정상 | 위반 |  |
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N09 | 정상 | 위반 |  |
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N10 | 정상 | 위반 |  |
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N11 | 정상 | 위반 |  |
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N12 | 정상 | 위반 |  |
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N13 | 정상 | 위반 |  |
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N14 | 정상 | 위반 |  |
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N15 | 정상 | 위반 |  |
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N16 | 정상 | 위반 |  |
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N17 | 정상 | 위반 |  |
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N18 | 정상 | 위반 |  |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N01 | 정상 | 위반 |  |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N02 | 정상 | 위반 |  |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N03 | 정상 | 위반 |  |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N04 | 정상 | 위반 |  |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N05 | 정상 | 위반 |  |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N06 | 정상 | 위반 |  |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N07 | 정상 | 위반 |  |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N09 | 정상 | 위반 |  |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N10 | 정상 | 위반 |  |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N12 | 정상 | 위반 |  |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N14 | 정상 | 위반 |  |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N15 | 정상 | 위반 |  |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N16 | 정상 | 위반 |  |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N17 | 정상 | 위반 |  |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N18 | 정상 | 위반 |  |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N20 | 정상 | 위반 |  |
| C | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V11 | 위반 | 정상 | 없음 |
| C | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V18 | 위반 | 정상 | 영양보급 |
| C | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V21 | 위반 | 정상 | 없음 |
| C | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V24 | 위반 | 정상 | 없음 |
