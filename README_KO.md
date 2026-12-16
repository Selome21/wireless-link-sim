# 무선 링크 시뮬레이터

단계별로 만드는 Python 무선 링크 시뮬레이터입니다.

## 진행 상황
1단계 (AWGN 채널의 BPSK): 진행 중.

## 실행 방법
    pip install -r requirements.txt
    python -m pytest

## 개발 순서
1. AWGN 채널의 BPSK, 이론값과 비교
2. 레일리 페이딩과 BER 그래프
3. 순차 간섭 제거(SIC)를 적용한 2사용자 NOMA
4. HARQ 재전송
5. 재구성 가능한 지능형 표면(RIS) 링크
