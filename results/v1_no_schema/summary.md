| 조건 | 모델 | 재현율 | 오탐률(전체) | 오탐률(easy) | 오탐률(hard) | 호 정확도 | 정확도 | 파싱실패 | 평균 초/문장 |
|---|---|---|---|---|---|---|---|---|---|
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | 28/30 (93%) | 18/20 (90%) | 13/13 (100%) | 5/7 (71%) | 10/28 (36%) | 30/50 (60%) | 1 | 3.4 |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | 30/30 (100%) | 17/20 (85%) | 11/13 (85%) | 6/7 (86%) | 7/30 (23%) | 33/50 (66%) | 0 | 5.7 |
| C | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | 13/30 (43%) | 0/20 (0%) | 0/13 (0%) | 0/7 (0%) | 5/13 (38%) | 33/50 (66%) | 0 | 5.1 |

## 틀린 문장

| 조건 | 모델 | id | 정답 | 예측 | 비고 |
|---|---|---|---|---|---|
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V05 | 위반 | 정상 |  |
| A | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V13 | 위반 | 파싱실패 |  |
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
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N13 | 정상 | 위반 |  |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N14 | 정상 | 위반 |  |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N15 | 정상 | 위반 |  |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N16 | 정상 | 위반 |  |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N17 | 정상 | 위반 |  |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N18 | 정상 | 위반 |  |
| B | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | N20 | 정상 | 위반 |  |
| C | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V01 | 위반 | 정상 | ... |
| C | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V05 | 위반 | 정상 | ... |
| C | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V08 | 위반 | 정상 | ... |
| C | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V09 | 위반 | 정상 | ... |
| C | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V10 | 위반 | 정상 | ... |
| C | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V11 | 위반 | 정상 | ... |
| C | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V12 | 위반 | 정상 | ... |
| C | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V15 | 위반 | 정상 | 질병: 암 |
| C | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V17 | 위반 | 정상 | ... |
| C | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V18 | 위반 | 정상 | 영양보급 |
| C | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V19 | 위반 | 정상 | ... |
| C | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V20 | 위반 | 정상 | ... |
| C | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V21 | 위반 | 정상 | ... |
| C | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V22 | 위반 | 정상 | ... |
| C | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V24 | 위반 | 정상 | ...살찌지 않는 체질로 바꿔 드려요... |
| C | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V28 | 위반 | 정상 | 암 예방 |
| C | llamacpp:qwen2.5-3b-instruct-q4_k_m.gguf | V29 | 위반 | 정상 | 먹기만 하면 지방을 녹여 배출해 줍니다 |
