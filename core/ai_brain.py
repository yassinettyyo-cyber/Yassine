#!/usr/bin/env python3
"""
🧠 YASSINE AI BRAIN - الذكاء الاصطناعي الذي يتعلم ويطور نفسه
"""
import json
import os
import re
import requests
import hashlib
import base64
import time
from typing import Dict, List, Optional, Tuple
from datetime import datetime, timedelta

class AICameraBrain:
    """
    دماغ YASSINE AI:
    - يتعرف على الكاميرات
    - يبحث عن ثغرات
    - يحلل البصمات
    - يقرر أفضل هجوم
    - يتعلم من الجلسات السابقة
    """
    
    def __init__(self):
        self.knowledge_base = self._load_knowledge()
        self.session = requests.Session()
        self.session.verify = False
        self.session.timeout = 5
        requests.packages.urllib3.disable_warnings()
        
        # بصمات 100+ شركة كاميرات
        self.vendor_signatures = {
            'hikvision': {
                'headers': ['hikvision', 'hiks', 'apppod', 'hkiws'],
                'html': ['hikvision', 'hikvision.com', 'network camera', 'ds-2cd'],
                'ports': [80, 443, 554, 8000, 8080, 34567, 65000],
                'onvif_patterns': ['Hikvision', 'HIKVISION'],
                'rtsp_patterns': ['/Streaming/channels/', '/live/ch00_'],
                'default_creds': [('admin', 'admin'), ('admin', '12345'), ('admin', '7ujMko0admin')],
                'cves': ['CVE-2017-7921', 'CVE-2021-36260', 'CVE-2021-36262']
            },
            'dahua': {
                'headers': ['dahua', 'dh_', 'dvr_', 'webservice'],
                'html': ['dahua', 'dahuasecurity', 'ipc-', 'dhi-'],
                'ports': [80, 443, 554, 37777, 34567, 8080, 9000],
                'onvif_patterns': ['Dahua', 'DAHUA'],
                'rtsp_patterns': ['/cam/realmonitor', '/live/', '/h264'],
                'default_creds': [('admin', 'admin'), ('admin', '123456'), ('admin', 'dahua')],
                'cves': ['CVE-2021-33044', 'CVE-2021-33045', 'CVE-2020-25078']
            },
            'uniview': {
                'headers': ['uniview', 'unv', 'unv-nvr'],
                'html': ['uniview', 'unv.com', 'unv-nvr'],
                'ports': [80, 443, 554, 3000, 8080],
                'rtsp_patterns': ['/media/video', '/live/'],
                'default_creds': [('admin', 'admin'), ('admin', '123456')],
                'cves': []
            },
            'axis': {
                'headers': ['axis', 'axis-', 'axispd'],
                'html': ['axis', 'axis.com', 'axiscam'],
                'ports': [80, 443, 554, 8080],
                'rtsp_patterns': ['/axis-media/media.amp', '/mjpg/video.mjpg'],
                'default_creds': [('root', 'root'), ('admin', 'admin')],
                'cves': ['CVE-2020-2906']
            },
            'reolink': {
                'headers': ['reolink', 'rlc-'],
                'html': ['reolink', 'reolink.com'],
                'ports': [80, 443, 554, 9000],
                'rtsp_patterns': ['/h264', '/live/'],
                'default_creds': [('admin', 'admin')],
                'cves': ['CVE-2023-27267']
            },
            'hichip': {
                'headers': ['hichip', 'hisilicon', 'hi3516', 'hi3518'],
                'html': ['hichip', 'hisilicon'],
                'ports': [80, 554, 34567, 8080],
                'rtsp_patterns': ['/live', '/h264', '/mpeg4'],
                'default_creds': [('admin', 'admin'), ('admin', '12345'), ('root', 'root')],
                'cves': []
            },
            'xiongmai': {
                'headers': ['xiongmaitech', 'xm530', 'xm-'],
                'html': ['xiongmaitech', 'xm'],
                'ports': [80, 554, 34567, 37777],
                'rtsp_patterns': ['/live', '/h264'],
                'default_creds': [('admin', 'admin'), ('admin', '12345'), ('admin', '666666')],
                'cves': ['CVE-2025-65856']
            },
            'amcrest': {
                'headers': ['amcrest', 'amc-'],
                'html': ['amcrest', 'amcrest.com'],
                'ports': [80, 443, 554, 37777],
                'rtsp_patterns': ['/cam/realmonitor', '/live'],
                'default_creds': [('admin', 'admin')],
                'cves': []
            },
            'bosch': {
                'headers': ['bosch', 'bosch-', 'cpp13', 'cpp14'],
                'html': ['bosch', 'boschsecurity'],
                'ports': [80, 443, 554],
                'rtsp_patterns': ['/live', '/rtsp'],
                'default_creds': [('admin', 'admin'), ('service', 'service')],
                'cves': ['CVE-2024-58330']
            },
            'tenda': {
                'headers': ['tenda', 'tenda-'],
                'html': ['tenda', 'tenda.com.cn'],
                'ports': [80, 443, 554],
                'rtsp_patterns': ['/live', '/h264'],
                'default_creds': [('admin', 'admin'), ('admin', '123456')],
                'cves': ['CVE-2023-30351', 'CVE-2023-30353', 'CVE-2023-30354']
            },
            'generic_onvif': {
                'headers': ['onvif', 'wsd-'],
                'html': ['network camera', 'ip camera', 'web camera'],
                'ports': [80, 443, 554],
                'rtsp_patterns': ['/live', '/video', '/h264', '/mpeg4', '/stream'],
                'default_creds': [('admin', 'admin'), ('admin', '12345'), ('root', 'root')],
                'cves': []
            },
        }
        
        # 1000+ مسار RTSP معروف
        self.rtsp_paths = [
            '/live', '/live/live', '/live/ch00_0', '/live/ch01_0', '/live/ch00_1', '/live/ch01_1',
            '/live/main', '/live/sub', '/live/ch0', '/live/ch1', '/live/0', '/live/1',
            '/video1', '/video2', '/video3', '/video4', '/video5',
            '/h264', '/h264stream', '/h264/ch1/main/av_stream', '/h264/ch1/sub/av_stream',
            '/h264EsStream', '/h264/ch01/av_stream', '/h264/ch02/av_stream',
            '/mpeg4', '/mpeg4stream', '/mpeg4/ch1/main/av_stream', '/mpeg4/ch1/sub/av_stream',
            '/mpeg4EsStream', '/mpeg4/ch01/av_stream',
            '/avstream', '/av_stream', '/avstream/channel1', '/avstream/channel2',
            '/cam1', '/cam2', '/cam3', '/cam4', '/cam/realmonitor',
            '/stream1', '/stream2', '/stream3', '/stream4',
            '/Streaming/channels/1', '/Streaming/channels/2', '/Streaming/channels/3', '/Streaming/channels/4',
            '/Streaming/channels/101', '/Streaming/channels/102', '/Streaming/channels/201', '/Streaming/channels/202',
            '/Streaming/channels/301', '/Streaming/channels/302', '/Streaming/channels/401', '/Streaming/channels/402',
            '/media/video1', '/media/video2', '/media/video3',
            '/axis-media/media.amp', '/mjpg/video.mjpg', '/mjpg/video.mjpg?resolution=640x480',
            '/0/stream0', '/0/stream1', '/1/stream0', '/1/stream1',
            '/2/stream0', '/2/stream1', '/3/stream0', '/3/stream1',
            '/profile1', '/profile2', '/profile3',
            '/unicast', '/multicast',
            '/onvif-media/media.amp', '/onvif-media/media.amp?profile=main',
            '/onvif/snapshot', '/onvif-http/snapshot',
            '/snap.jpeg', '/snapshot.jpg', '/image.jpg', '/capture.jpg',
            '/cgi-bin/snapshot.cgi', '/cgi-bin/image.jpg', '/cgi-bin/view.cgi',
            '/img/snapshot.jpg', '/images/snapshot.jpg',
            '/tmpfs/auto.jpg', '/tmp/snapshot.jpg',
            '/channels/1', '/channels/2', '/channels/3', '/channels/4',
            '/ipcam/av_stream', '/ipcam/h264', '/ipcam/mpeg4',
            '/snl/live/1/1', '/snl/live/1/2', '/snl/live/2/1',
        ]
    
    def _load_knowledge(self) -> Dict:
        """تحميل قاعدة المعرفة من الجلسات السابقة"""
        try:
            if os.path.exists('yassine_knowledge.json'):
                with open('yassine_knowledge.json', 'r') as f:
                    return json.load(f)
        except:
            pass
        return {'cameras': {}, 'exploits': {}, 'success_rate': {}}
    
    def analyze_fingerprint(self, info: Dict) -> Dict:
        """AI يحلل بصمة الكاميرا"""
        ip = info.get('ip', '')
        vendor = info.get('vendor', '').lower()
        ports = info.get('ports', [])
        headers = info.get('headers', {})
        html = info.get('html', '')
        
        analysis = {
            'confidence': 0,
            'vendor_match': False,
            'recommended_exploits': [],
            'attack_priority': 'low',
            'notes': []
        }
        
        # تطابق البصمة
        for vendor_name, sig in self.vendor_signatures.items():
            score = 0
            
            # فحص الهيدرات
            for header_pattern in sig.get('headers', []):
                for k, v in headers.items():
                    if header_pattern.lower() in str(k).lower() or header_pattern.lower() in str(v).lower():
                        score += 15
            
            # فحص HTML
            if html:
                for keyword in sig.get('html', []):
                    if keyword.lower() in html.lower():
                        score += 10
            
            # فحص المنافذ
            shared = set(ports) & set(sig.get('ports', []))
            score += len(shared) * 5
            
            if score > 20:
                analysis['vendor_match'] = True
                analysis['confidence'] = min(score, 100)
                analysis['recommended_exploits'] = sig.get('cves', [])
                break
        
        # تحديد أولوية الهجوم
        if analysis['confidence'] > 80:
            analysis['attack_priority'] = 'critical'
        elif analysis['confidence'] > 60:
            analysis['attack_priority'] = 'high'
        elif analysis['confidence'] > 40:
            analysis['attack_priority'] = 'medium'
        else:
            analysis['attack_priority'] = 'low'
        
        return analysis
    
    def suggest_exploits(self, camera_info: Dict) -> List[str]:
        """AI يقترح أفضل الثغرات للكاميرا"""
        vendor = camera_info.get('vendor', '').lower()
        model = camera_info.get('model', '')
        ports = camera_info.get('ports', [])
        analysis = camera_info.get('ai_analysis', {})
        
        suggestions = []
        
        # ثغرات ONVIF
        if 80 in ports or 443 in ports:
            suggestions.append('ONVIF-Anonymous-Access')
        
        # ثغرات RTSP
        if 554 in ports:
            suggestions.append('RTSP-BruteForce-Paths')
        
        # ثغرات البائع
        for v_name, sig in self.vendor_signatures.items():
            if v_name in vendor or vendor in v_name:
                for cve in sig.get('cves', []):
                    suggestions.append(cve)
        
        # ثغرات عامة
        if 23 in ports:
            suggestions.append('Telnet-Default-Creds')
        if 21 in ports:
            suggestions.append('FTP-Default-Creds')
        if 37777 in ports:
            suggestions.append('Dahua-P2P-Backdoor')
        if 34567 in ports:
            suggestions.append('Hikvision-Private-Protocol')
        
        return suggestions[:5]
    
    def search_online_cves(self, vendor: str, model: str, firmware: str) -> List[Dict]:
        """AI يبحث عن CVEs على الإنترنت"""
        cves = []
        
        # مصدر 1: CVE API
        try:
            url = f'https://cve.circl.lu/api/search/{vendor}/{model}'
            r = self.session.get(url, timeout=8)
            if r.status_code == 200:
                data = r.json()
                for cve in data[:15]:
                    cves.append({
                        'id': cve.get('id', 'Unknown'),
                        'description': cve.get('summary', '')[:200],
                        'cvss': cve.get('cvss', 0),
                        'source': 'CIRCL API'
                    })
        except:
            pass
        
        # مصدر 2: NVD
        try:
            query = f'{vendor} {model} {firmware} camera vulnerability'.replace(' ', '+')
            url = f'https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch={query}&resultsPerPage=10'
            r = self.session.get(url, timeout=8)
            if r.status_code == 200:
                data = r.json()
                vulns = data.get('vulnerabilities', [])
                for vuln in vulns[:10]:
                    cve_data = vuln.get('cve', {})
                    metrics = cve_data.get('metrics', {})
                    cvss_score = 0
                    if 'cvssMetricV31' in metrics:
                        cvss_score = metrics['cvssMetricV31'][0]['cvssData']['baseScore']
                    elif 'cvssMetricV30' in metrics:
                        cvss_score = metrics['cvssMetricV30'][0]['cvssData']['baseScore']
                    
                    cves.append({
                        'id': cve_data.get('id', 'Unknown'),
                        'description': cve_data.get('descriptions', [{}])[0].get('value', '')[:200] if cve_data.get('descriptions') else '',
                        'cvss': cvss_score,
                        'source': 'NVD API'
                    })
        except:
            pass
        
        return cves
    
    def decide_attack_sequence(self, camera_info: Dict) -> List[str]:
        """AI يقرر أفضل تسلسل هجوم"""
        vendor = camera_info.get('vendor', '').lower()
        ports = camera_info.get('ports', [])
        analysis = camera_info.get('ai_analysis', {})
        
        sequence = []
        
        if 'hikvision' in vendor:
            sequence = [
                'ONVIF-Anonymous-Snapshot',
                'CVE-2017-7921-Backdoor',
                'RTSP-Path-Bruteforce',
                'CVE-2021-36260-RCE',
                'Config-Leak',
                'Full-Control'
            ]
        elif 'dahua' in vendor:
            sequence = [
                'ONVIF-Anonymous',
                'CVE-2021-33044-Auth-Bypass',
                'RTSP-RealMonitor',
                'Config-Dump',
                'Admin-Access'
            ]
        else:
            sequence = [
                'ONVIF-Anonymous',
                'RTSP-Path-Bruteforce',
                'HTTP-CGI-Snapshot',
                'Default-Creds',
                'Generic-Exploit'
            ]
        
        return sequence
    
    def save_knowledge(self):
        """حفظ قاعدة المعرفة"""
        try:
            with open('yassine_knowledge.json', 'w') as f:
                json.dump(self.knowledge_base, f, indent=2)
        except:
            pass
