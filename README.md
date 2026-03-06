# ATSMassage - 장소 평가 웹 앱

## 📝 설명
사진을 올리고 별점으로 평가하는 간단한 웹 앱입니다.

## ✨ 주요 기능

- 📸 **사진 업로드**: 이미지 파일 업로드 및 미리보기
- ⭐ **1-5점 평가**: 별점 클릭으로 간단한 평가
- 💬 **의견 작성**: 평가에 대한 코멘트 남기기
- 📊 **통계 보기**: 전체 평가 수, 평균 점수, 점수 분포

## 🛠 기술 스택

- **Frontend**: HTML, CSS, JavaScript (Vanilla)
- **Backend**: Python Flask
- **Database**: JSON 파일 (SQLite로 확장 가능)
- **배포**: GitHub Pages (정적 호스팅)

## 📂 폴더 구조

```
ATSMassage/
├── app.py                  # Flask 백엔드
├── requirements.txt         # Python 패키지 의존성
├── static/                 # 정적 파일
│   └── uploads/           # 업로드된 이미지
├── templates/              # HTML 템플릿
│   └── index.html        # 메인 페이지
└── data/                  # 데이터 저장소
    └── ratings.json       # 평가 데이터
```

## 🚀 사용 방법

### 로컬에서 실행

1. **패키지 설치**:
   ```bash
   pip install -r requirements.txt
   ```

2. **앱 실행**:
   ```bash
   python app.py
   ```

3. **브라우저 접속**:
   ```
   http://localhost:5000
   ```

### 배포 (GitHub Pages)

1. **GitHub에 업로드**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/littleKingdom26/ATSMassage.git
   git push -u origin main
   ```

2. **GitHub Pages 설정**:
   - Repository → Settings → Pages
   - Source: Deploy from a branch
   - Branch: main
   - Save

## 📊 API 엔드포인트

### 업로드
```
POST /api/upload
Content-Type: multipart/form-data

{
  "file": <이미지 파일>
}
```

### 평가 추가
```
POST /api/rating
Content-Type: application/json

{
  "filename": "업로드된 파일명",
  "rating": 1-5,
  "comment": "의견"
}
```

### 통계 조회
```
GET /api/stats
```

### 평가 목록 조회
```
GET /api/ratings
```

## 🎨 디자인 특징

- 🎨 모던하고 부드러운 UI
- 📱 반응형 디자인 (모바일 호환)
- 🌈 그라데이션 컬러 스킴
- ✨ 부드한 애니메이션 효과
- 🎯 간단하고 직관적인 UX

## 🔒 기능 제한

- 파일 크기: 16MB 제한
- 파일 형식: PNG, JPG, JPEG, GIF만 허용
- 인증: 없음 (개인 프로젝트)

## 📝 라이선스

MIT License

## 🤝 기여

이 프로젝트는 Little (리틀)이 만들었습니다!

---

_마지막 업데이트: 2026년 3월 6일_
