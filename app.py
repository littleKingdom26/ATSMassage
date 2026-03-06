#!/usr/bin/env python3
"""
ATSMassage - 간단한 장소 평가 웹 앱
"""

from flask import Flask, render_template, request, jsonify
import json
import os
from werkzeug.utils import secure_filename
from datetime import datetime

app = Flask(__name__)

# 설정
UPLOAD_FOLDER = 'static/uploads'
RATING_FILE = 'data/ratings.json'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH

# 폴더 생성
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs('data', exist_ok=True)

def allowed_file(filename):
    """허용된 파일 확장자 확인"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def load_ratings():
    """평가 데이터 로드"""
    try:
        if os.path.exists(RATING_FILE):
            with open(RATING_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
    except Exception as e:
        print(f'평가 데이터 로드 실패: {e}')
    return []

def save_ratings(ratings):
    """평가 데이터 저장"""
    try:
        with open(RATING_FILE, 'w', encoding='utf-8') as f:
            json.dump(ratings, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f'평가 데이터 저장 실패: {e}')
        return False

@app.route('/')
def index():
    """메인 페이지"""
    return render_template('index.html')

@app.route('/api/upload', methods=['POST'])
def upload_file():
    """사진 업로드"""
    try:
        if 'file' not in request.files:
            return jsonify({'success': False, 'error': '파일이 없습니다'}), 400

        file = request.files['file']

        if file.filename == '':
            return jsonify({'success': False, 'error': '파일이 선택되지 않았습니다'}), 400

        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            
            # 파일명에 타임스탬프 추가
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            name, ext = os.path.splitext(filename)
            filename = f"{name}_{timestamp}{ext}"
            
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)

            return jsonify({
                'success': True,
                'filename': filename,
                'url': f'/static/uploads/{filename}'
            })
        else:
            return jsonify({'success': False, 'error': '허용되지 않는 파일 형식입니다'}), 400

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/rating', methods=['POST'])
def add_rating():
    """평가 추가"""
    try:
        data = request.get_json()
        
        rating = {
            'id': len(load_ratings()) + 1,
            'filename': data.get('filename', ''),
            'rating': data.get('rating', 5),
            'comment': data.get('comment', ''),
            'date': datetime.now().isoformat()
        }
        
        ratings = load_ratings()
        ratings.append(rating)
        
        if save_ratings(ratings):
            return jsonify({'success': True, 'rating': rating})
        else:
            return jsonify({'success': False, 'error': '평가 저장 실패'}), 500

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/ratings', methods=['GET'])
def get_ratings():
    """모든 평가 조회"""
    try:
        ratings = load_ratings()
        return jsonify({'success': True, 'ratings': ratings})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """통계 조회"""
    try:
        ratings = load_ratings()
        
        if not ratings:
            return jsonify({'success': True, 'stats': {'total': 0, 'average': 0, 'distribution': {}}})
        
        # 평균 점수 계산
        total = len(ratings)
        average = sum(r['rating'] for r in ratings) / total
        
        # 점수 분포
        distribution = {}
        for r in ratings:
            rating = r['rating']
            distribution[rating] = distribution.get(rating, 0) + 1
        
        return jsonify({
            'success': True,
            'stats': {
                'total': total,
                'average': round(average, 1),
                'distribution': distribution
            }
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

if __name__ == '__main__':
    print('🚀 ATSMassage 앱 시작...')
    print(f'📁 업로드 폴더: {UPLOAD_FOLDER}')
    print(f'📊 평가 파일: {RATING_FILE}')
    app.run(debug=True, host='0.0.0.0', port=5000)
