"""
AI 문서 분석 서비스
"""
import os
from config import Config

def analyze_document(content):
    """
    문서 내용을 AI로 분석하여 요약, 키워드, 핵심 내용을 추출
    
    Args:
        content (str): 분석할 문서 내용
    
    Returns:
        dict: {
            '요약': '문서 요약',
            '키워드': ['키워드1', '키워드2', ...],
            '핵심내용': ['핵심내용1', '핵심내용2', ...]
        }
    """
    
    # OpenAI API 사용 여부 확인
    if Config.OPENAI_API_KEY:
        return _analyze_with_openai(content)
    else:
        # 기본 분석 (간단한 텍스트 처리)
        return _analyze_with_simple_method(content)

def _analyze_with_openai(content):
    """
    OpenAI API를 사용한 분석
    """
    try:
        import openai
        openai.api_key = Config.OPENAI_API_KEY
        
        prompt = f"""다음 문서를 분석하여 한국어로 다음을 제공해주세요:
1. 200자 이내의 요약
2. 5개의 주요 키워드 (쉼표로 구분)
3. 3개의 핵심 내용 (번호 매기기)

문서:
{content}

응답 형식:
요약: [요약]
키워드: [키워드1, 키워드2, ...]
핵심내용: [핵심내용1], [핵심내용2], [핵심내용3]"""
        
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=1000
        )
        
        result_text = response['choices'][0]['message']['content']
        return _parse_analysis_response(result_text)
        
    except Exception as e:
        print(f"OpenAI 분석 오류: {e}")
        return _analyze_with_simple_method(content)

def _analyze_with_simple_method(content):
    """
    간단한 텍스트 처리를 통한 분석
    """
    # 문장 분할
    sentences = content.replace('\n', ' ').split('.')
    sentences = [s.strip() for s in sentences if s.strip()]
    
    # 요약: 처음 3개 문장
    summary = '. '.join(sentences[:3]) + '.' if sentences else '내용을 분석할 수 없습니다'
    
    # 키워드: 긴 단어들 추출 (간단한 방식)
    words = content.split()
    keywords = sorted(set([w for w in words if len(w) > 3]), key=len, reverse=True)[:5]
    
    # 핵심 내용: 가장 긴 문장들
    key_points = sorted(sentences, key=len, reverse=True)[:3]
    
    return {
        '요약': summary,
        '키워드': keywords if keywords else ['분석', '문서', '내용'],
        '핵심내용': key_points
    }

def _parse_analysis_response(response_text):
    """
    OpenAI 응답 파싱
    """
    lines = response_text.split('\n')
    
    summary = ''
    keywords = []
    key_points = []
    
    for line in lines:
        if '요약:' in line:
            summary = line.replace('요약:', '').strip()
        elif '키워드:' in line:
            keyword_str = line.replace('키워드:', '').strip()
            keywords = [k.strip() for k in keyword_str.split(',')]
        elif '핵심내용:' in line:
            point_str = line.replace('핵심내용:', '').strip()
            key_points = [p.strip() for p in point_str.split(',')]
    
    return {
        '요약': summary,
        '키워드': keywords[:5],
        '핵심내용': key_points[:3]
    }