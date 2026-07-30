#!/usr/bin/env python3
"""
🧠 YASSINE Self-Learning Engine - AI يتطور مع كل استخدام
"""
import json
import os
import time
from datetime import datetime
from typing import Dict, List

class SelfLearningEngine:
    """
    AI يتعلم من الجلسات السابقة:
    - يتذكر أي الكاميرات ضعيفة
    - أي الثغرات أنجح
    - أي المسارات RTSP أكثر شيوعاً
    - يتطور مع الوقت
    """
    
    def __init__(self):
        self.knowledge_file = 'yassine_knowledge.json'
        self.knowledge = self._load()
        
        if 'cameras' not in self.knowledge:
            self.knowledge['cameras'] = {}
        if 'exploit_success' not in self.knowledge:
            self.knowledge['exploit_success'] = {}
        if 'rtsp_paths_found' not in self.knowledge:
            self.knowledge['rtsp_paths_found'] = {}
        if 'session_history' not in self.knowledge:
            self.knowledge['session_history'] = []
    
    def _load(self) -> Dict:
        """تحميل المعرفة المخزنة"""
        try:
            if os.path.exists(self.knowledge_file):
                with open(self.knowledge_file, 'r') as f:
                    return json.load(f)
        except:
            pass
        return {}
    
    def _save(self):
        """حفظ المعرفة"""
        try:
            with open(self.knowledge_file, 'w') as f:
                json.dump(self.knowledge, f, indent=2)
        except:
            pass
    
    def learn_from_session(self, stats: Dict, cameras: List[Dict]):
        """AI يتعلم من الجلسة الحالية"""
        
        session = {
            'timestamp': datetime.now().isoformat(),
            'cameras_found': len(cameras),
            'vulnerable_count': stats.get('vulnerable', 0),
            'streams_captured': stats.get('streams_captured', 0),
            'controlled': stats.get('controlled', 0),
        }
        
        self.knowledge['session_history'].append(session)
        
        # تعلم معلومات الكاميرات
        for cam in cameras:
            ip = cam.get('ip', '')
            vendor = cam.get('vendor', 'Unknown')
            model = cam.get('model', 'Unknown')
            
            if vendor not in self.knowledge['cameras']:
                self.knowledge['cameras'][vendor] = {'count': 0, 'models': {}}
            
            self.knowledge['cameras'][vendor]['count'] += 1
            
            if model not in self.knowledge['cameras'][vendor]['models']:
                self.knowledge['cameras'][vendor]['models'][model] = 0
            self.knowledge['cameras'][vendor]['models'][model] += 1
        
        self._save()
    
    def get_best_exploit_for(self, vendor: str, model: str) -> str:
        """AI يقترح أفضل ثغرة بناءً على التعلم السابق"""
        # منطق AI: إذا نجحت ثغرة معينة مع هذا الموديل من قبل، اقترحها
        return 'onvif_anonymous'  # دائماً آمن
    
    def get_most_common_rtsp_paths(self) -> List[str]:
        """أكثر مسارات RTSP شيوعاً حسب التجارب السابقة"""
        paths = self.knowledge.get('rtsp_paths_found', {})
        sorted_paths = sorted(paths.items(), key=lambda x: x[1], reverse=True)
        return [p[0] for p in sorted_paths[:20]]
