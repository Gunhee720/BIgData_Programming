# BIgData_Programming
빅데이터를 다루기 위한 MapReduce, Spark, Sqoop, Flume 등 다양한 Hadoop echo system의 프레임워크 실습


### 📑 폴더 상세

- **GCP_MapReduce사용해서정렬/**  
  _(HDFS & MapReduce 실습: 영화 데이터 평균 평점 계산 및 정렬)_  
  - `avg-ratings-sort.py` → mrjob 기반 평균 평점 계산  
  - `avg-ratings-sort_v2.py` → 역순 (정렬 로직 보완)  
  - `avg-timestamp.py` 
  - `GCP_MapReduce사용해서정렬.pdf` → 실습 보고서  
  - `코드 결과(평균평점오름차순).txt` → 오름차순 결과  
  - `코드결과(평균평점내림차순).txt` → 내림차순 결과  

- **MNIST_LR모델학습/**  
  _(머신러닝: MNIST 데이터셋 분류 모델 학습)_  
  - `MNIST_LR모델학습.ipynb` → Logistic Regression 학습 코드  
  - `MNIST_LR모델학습.pdf` → 실행 결과 보고서  

- **Mobile Price Classification data_featureselection/**  
  _(머신러닝: 휴대폰 가격대 분류, 피처 선택 + 로지스틱 회귀)_  
  - `archive/` → 원본 데이터셋  
  - `Mobile Price Classification data_featureselection.ipynb` → 피처 선택 및 분류 실습 코드  
  - `Mobile Price Classification data_featureselection.pdf` → 실행 결과 보고서  

- **Moviedata_예측평점구하기with item-item/**  
  _(추천시스템: Item-Item Collaborative Filtering 기반 영화 평점 예측)_  
  - `Moviedata_예측평점구하기with item-item.ipynb` → 평점 예측 코드  
  - `Moviedata_예측평점구하기with item-item.pdf` → 실행 결과 (RMSE 비교 포함)  

- **Pig Latin사용해서 영화데이터 정렬/**  
  _(Pig & SQL 실습: 영화 데이터 정렬)_  
  - `Pig Latin사용해서 영화데이터 정렬.pdf` → Pig 실행 결과  
  - `Pig 영화데이터 정렬코드` → Pig Latin 스크립트  
  - `SQL영화데이터 정렬코드.sql` → SQL 스크립트  

- **Spark사용해서특정영화찾기/**  
  _(Spark 실습: 특정 조건의 영화 데이터 필터링)_  
  - `Spark사용해서특정영화찾기.pdf` → Spark 실행 결과  
  - `Spark사용해서특정영화찾기.py` → RDD 기반 Spark 코드  
  - `Spark사용해서특정영화찾기_SQL.py` → Spark SQL 기반 코드  


## 🛠️ 환경 설정

- **클라우드 환경**: GCP (Ubuntu VM, Hadoop Docker, Ambari)  
- **Big Data Frameworks**:
  - Hadoop 3.x
  - Spark 2.x
  - Hive, Pig
  - Kafka, Flume, Sqoop
- **언어 & 라이브러리**:
  - Python 3.6+
  - mrjob
  - PySpark
  - NumPy, pandas, scikit-learn
- **도구**:
  - Putty (Windows SSH 접속)
  - Jupyter Notebook
  - Ambari Web UI

---

## 📌 실습별 상세 설명

### 1. **GCP 환경 구축**
- VM 생성 및 SSH 접속 (Putty, Private Key)  
- Ambari Web UI로 Hadoop 관리  
- Zsh, Vim 환경 설정  

---

### 2. **HDFS & MapReduce**
- MovieLens 데이터 업로드  
- Python(mrjob) 기반 WordCount 구현 (`wordcount.py`)  
- `avg-ratings-sort.py`: 영화별 평균 평점 계산 및 정렬  

---

### 3. **Pig & Hive**
- Pig Latin으로 데이터 분석:  
  - 영화 장르별 평가 횟수와 평균 평점 계산  
  - 30회 이상 평가된 영화만 추출 후 정렬  
- HiveQL을 활용한 SQL 기반 쿼리 실습  

---

### 4. **Spark**
- **RDD / DataFrame / SQL** 활용  
- 특정 조건(평가 횟수 ≥ 30 & 평균 평점 < 2.0)의 영화 검색 (`Spark사용해서특정영화찾기.py`)  
- MLlib을 활용한 데이터 분석 (`12_1 Spark2.pdf`)  

---

### 5. **Sqoop & Flume**
- **Sqoop**: MySQL ↔ HDFS 간 데이터 Import/Export  
- **Flume**: 로그 데이터 수집 및 HDFS 저장  

---

### 6. **Kafka & Spark Streaming**
- Kafka Pub/Sub 구조 이해 및 토픽 생성  
- Spark Streaming으로 실시간 워드카운트 / 상태 관리 (`updateStateByKey`)  

---

### 7. **머신러닝 / 추천시스템**
- **MNIST Logistic Regression** (`MNIST_LR모델학습.ipynb`) → 이미지 분류 모델 학습  
- **Item-Item Collaborative Filtering** (`Moviedata_예측평점구하기with item-item.ipynb`)  
  - Cosine Similarity 기반 평점 예측  
  - Pearson Correlation 기반 평점 예측  
  - RMSE 비교 실험  

---

## 🚀 실행 방법

### Hadoop / MapReduce
```bash
hdfs dfs -put ratings.csv /user/maria_dev/
python3 avg-ratings-sort.py -r hadoop ratings.csv > output.txt
