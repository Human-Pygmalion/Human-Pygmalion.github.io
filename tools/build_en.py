#!/usr/bin/env python3
"""Generate en/index.html from index.html (Korean source of truth).

Same markup/CSS/JS; only visible text is replaced from the table below.
Every source string must still exist in index.html - the script aborts on
a missing one so the English page can never silently drift from the Korean one.
Run after editing index.html:  python3 tools/build_en.py
"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
src = (ROOT / 'index.html').read_text(encoding='utf-8')

T = [
 ('<html lang="ko">', '<html lang="en">'),
 ('content="Human Pygmalion: 서울대학교 자율로봇지능 연구실(ARILab)의 풀사이즈 휴머노이드 제작 프로젝트. 몸(기구)과 제어를 함께 설계해 사람과 휴머노이드의 능력 격차를 줄입니다."',
  'content="Human Pygmalion: a full-size humanoid project at the Autonomous Robot Intelligence Lab (ARIL), Seoul National University. We co-design body and control to close the capability gap between humans and humanoids."'),
 ('content="서울대학교 자율로봇지능 연구실(ARILab)의 풀사이즈 휴머노이드 제작 프로젝트. 몸과 제어를 함께 설계합니다."',
  'content="A full-size humanoid project at ARIL, Seoul National University. Body and control, designed together."'),
 ('<meta property="og:url" content="https://human-pygmalion.github.io/">', '<meta property="og:url" content="https://human-pygmalion.github.io/en/">'),
 # hero
 ('사람이 할 수 있는 일을, 로봇도 할 수 있도록,<br>몸과 두뇌인 제어와 학습을 함께 설계하는 팀입니다.',
  'Whatever a human can do, a robot should be able to do too.<br>We design the body and the brain, control and learning, together.'),
 ('>팀에 합류하기</a>', '>Join the team</a>'),
 # recruiting
 ('새로운 도전적 여정에 함께할 여러분을 기다립니다.', 'We are looking for people to join a new and ambitious journey.'),
 ('QTY : 1~2명', 'OPENINGS : 1 to 2', 2), ('QTY : 1~3명', 'OPENINGS : 1 to 3'),
 ('<div class="pos-name">상체 기구 설계</div>', '<div class="pos-name">Upper-body Mechanical Design</div>'),
 ('<div class="pos-name">디지털 제작</div>', '<div class="pos-name">Digital Fabrication</div>'),
 ('<div class="pos-name">제어</div>', '<div class="pos-name">Control</div>'),
 ('<strong>Position 1</strong> - Humanoid arm, head 부품 설계, 해석 및 최적화<br><strong>Position 2</strong> - Humanoid 상체 내부 배선 및 전장 설계', '<strong>Position 1</strong> - Design, analyze, and optimize humanoid arm and head components<br><strong>Position 2</strong> - Design upper-body internal wiring and electrical systems'),
 ('요구 - Microcontroller 활용 프로젝트 경험, 기구 및 어셈블리 단위 3D CAD 경험', 'REQUIRED - Project experience using microcontrollers; component- and assembly-level 3D CAD experience'),
 ('설계된 부품을 정밀 가공(CNC, 3D 프린팅)으로 구현하는 제조 엔지니어링', 'Manufacturing engineering: turning designed parts into precision-machined (CNC) and 3D-printed hardware'),
 ('요구 - 3D 프린터, CNC 경험자, 2D / 3D 도면 작성에 관심', 'REQUIRED - 3D printing or CNC experience, interest in 2D / 3D drafting'),
 ('모터 제어, 강화학습 기반 보행 제어, 시스템 아키텍처 설계', 'Motor control, reinforcement-learning-based locomotion control, system architecture design'),
 ('요구 - C++/Python, 강화학습 또는 로보틱스 제어에 관심', 'REQUIRED - C++/Python, interest in reinforcement learning or robot control'),
 ('<div class="pos-name">Actuator 설계 및 제작</div>', '<div class="pos-name">Actuator Design &amp; Build</div>'),
 ('준직접구동(QDD) 액츄에이터의 코일과 감속기 설계 및 제작', 'Design and build coils and reducers for quasi-direct-drive (QDD) actuators'),
 ('요구 - PCB 제작 경험, BLDC 모터 및 FOC 컨트롤러 제작 또는 사용 경험, 기초 전기/전자 지식', 'REQUIRED - PCB fabrication experience; experience building or using BLDC motors and FOC controllers; basic electrical and electronics knowledge'),
 ('<div class="pos-name">로봇 손 설계 및 제작</div>', '<div class="pos-name">Robot Hand Design &amp; Build</div>'),
 ('오픈소스 로봇 손가락과 손을 분석하고, scratch부터 직접 설계 및 제작', 'Analyze open-source robot fingers and hands, then design and build one from scratch'),
 ('요구 - 경질/연질 소재, 텐던 또는 소형 액츄에이터 관련 경험', 'REQUIRED - Experience with rigid and flexible materials, tendons, or compact actuators'),
 ('프로젝트에 관심이 있다면 메일로 연락해 주세요.', 'Interested in the project? Send us an e-mail.'),
 ('지원기간 : 수시모집', 'Application period : rolling'),
 ('제출 문서 : 지원동기, 지원 파트, 관련 프로젝트나 경험을 형식 무관하게 정리 (추천 : PPT / MS Word → PDF)', 'What to submit : your motivation, the part you are applying for, and related projects or experience, in any format (recommended : PPT / MS Word exported to PDF)'),
 ('data-copied="주소를 복사했습니다" title="클릭하면 주소가 복사되고 메일 앱이 열립니다"', 'data-copied="Address copied" title="Click to copy the address and open your mail app"'),
 # roadmap
 ('STATUS - Huphy 1.0 상하체 조립 완료, 기립과 보행 제어 준비 중', 'STATUS - Huphy 1.0 upper and lower body assembled, standing and walking control in preparation'),
 ('<div class="rmap-name">하체 설계와 제작</div>', '<div class="rmap-name">Lower-body design and build</div>'),
 ('CAD 설계, CNC/3D프린팅 부품 가공, RobStride 액추에이터 통합 - Huphy 1.0', 'CAD design, CNC and 3D-printed parts, RobStride actuator integration - Huphy 1.0'),
 ('<div class="rmap-name">기립과 보행 제어</div>', '<div class="rmap-name">Standing and walking control</div>'),
 ('밸런싱 및 보행 제어기 개발, 센서 통합, Sim2Real 이식', 'Balancing and locomotion controllers, sensor integration, sim-to-real transfer'),
 ('<div class="rmap-name">상체 설계와 제작</div>', '<div class="rmap-name">Upper-body design and build</div>'),
 ('상체와 팔 설계 및 전신 하드웨어 완성', 'Torso and arm design, completing the full-body hardware'),
 ('<div class="rmap-name">다양한 환경 적응</div>', '<div class="rmap-name">Adapting to varied environments</div>'),
 ('다양한 환경에서도 유연하게 걷고, 춤추고, 무거운 페이로드를 운반', 'Walking robustly across environments, dancing, carrying heavy payloads'),
 # build log
 ('컨셉부터 실제 프로토타입 Huphy 1.0 제작까지의 여정', 'The journey from concept to the working prototype, Huphy 1.0'),
 ('data-caption="FULL : Huphy 1.0 전신 실물" aria-label="확대 보기: Huphy 1.0 전신 실물"', 'data-caption="FULL : Huphy 1.0 full body" aria-label="Enlarge: Huphy 1.0 full body"'),
 ('alt="Huphy 1.0 전신 조립 실물, 스튜디오 촬영"', 'alt="Studio photo of the assembled Huphy 1.0 full body"'),
 ('<span class="feat-idx">FULL</span>실물 - Huphy 1.0 전신', '<span class="feat-idx">FULL</span>Hardware - Huphy 1.0 full body'),
 ('data-caption="REAL : Huphy 1.0 하체 실물" aria-label="확대 보기: Huphy 1.0 하체 실물"', 'data-caption="REAL : Huphy 1.0 lower body" aria-label="Enlarge: Huphy 1.0 lower body"'),
 ('alt="Huphy 1.0 하체 조립 실물 사진"', 'alt="Photo of the assembled Huphy 1.0 lower body"'),
 ('<span class="feat-idx">REAL</span>실물 - Huphy 1.0 하체', '<span class="feat-idx">REAL</span>Hardware - Huphy 1.0 lower body'),
 ('data-caption="REAL : Huphy 1.0 상체 실물" aria-label="확대 보기: Huphy 1.0 상체 실물"', 'data-caption="REAL : Huphy 1.0 upper body" aria-label="Enlarge: Huphy 1.0 upper body"'),
 ('alt="Huphy 1.0 상체 실물, 머리와 어깨 커버, 스튜디오 촬영"', 'alt="Studio photo of the Huphy 1.0 upper body with head and shoulder covers"'),
 ('<span class="feat-idx">REAL</span>실물 - Huphy 1.0 상체', '<span class="feat-idx">REAL</span>Hardware - Huphy 1.0 upper body'),
 ('data-caption="CONCEPT : 초기 컨셉 스케치" aria-label="확대 보기: 초기 컨셉 스케치"', 'data-caption="CONCEPT : early concept sketches" aria-label="Enlarge: early concept sketches"'),
 ('alt="휴머노이드 외형 초기 컨셉 스케치 노트"', 'alt="Sketchbook with early humanoid concept drawings"'),
 ('<span class="feat-idx">CONCEPT</span>컨셉아트 - 초기 스케치', '<span class="feat-idx">CONCEPT</span>Concept art - early sketches'),
 ('data-caption="DESIGN : 외형 디자인 렌더" aria-label="확대 보기: 외형 디자인 렌더"', 'data-caption="DESIGN : exterior design render" aria-label="Enlarge: exterior design render"'),
 ('alt="휴머노이드 외형 디자인 CAD 렌더, 측면"', 'alt="Side-view CAD render of the humanoid exterior design"'),
 ('<span class="feat-idx">DESIGN</span>디자인 - 외형 렌더', '<span class="feat-idx">DESIGN</span>Design - exterior render'),
 ('data-caption="CAD : 다리 구동부 설계, 인체 오버레이" aria-label="확대 보기: 다리 구동부 CAD 설계 및 인체 오버레이"', 'data-caption="CAD : leg drivetrain design with human overlay" aria-label="Enlarge: leg drivetrain CAD with human body overlay"'),
 ('alt="다리 구동부 CAD 설계 단면 및 인체 골격 오버레이"', 'alt="Leg drivetrain CAD section with a human body overlay"'),
 ('<span class="feat-idx">CAD</span>설계 - 다리 구동부, 인체 오버레이', '<span class="feat-idx">CAD</span>Design - leg drivetrain, human overlay'),
 ('data-caption="FAB : 부품 정밀 가공 중" aria-label="확대 보기: 부품 정밀 가공 중"', 'data-caption="FAB : precision machining a part" aria-label="Enlarge: precision machining a part"'),
 ('alt="바이스에 고정한 부품을 렌치와 해머로 가공하는 모습"', 'alt="Working a part clamped in a vise with a wrench and hammer"'),
 ('<span class="feat-idx">FAB</span>가공 중 - 부품 정밀 가공', '<span class="feat-idx">FAB</span>In the shop - precision machining'),
 ('aria-label="다리 구동 테스트 동작 영상"', 'aria-label="Leg actuation test video"'),
 ('data-caption="CONTROL : 하체 기립 제어" aria-label="확대 보기: 하체 기립 제어"', 'data-caption="CONTROL : lower-body standing control" aria-label="Enlarge: lower-body standing control"'),
 ('alt="하체 기립 제어 3단계, 자세 추정 오버레이"', 'alt="Three stages of lower-body standing control with pose overlays"'),
 ('<span class="feat-idx">CONTROL</span>제어 - 하체 기립', '<span class="feat-idx">CONTROL</span>Control - lower-body standing'),
 ('<span class="feat-idx">MOTION</span>동작 - 다리 구동 테스트', '<span class="feat-idx">MOTION</span>Motion - leg actuation test'),
 ('data-caption="SIM : 시뮬레이션 모델" aria-label="확대 보기: 시뮬레이션 모델"', 'data-caption="SIM : simulation model" aria-label="Enlarge: simulation model"'),
 ('alt="다리 구동부 및 텔레오퍼레이션 마스터 암 시뮬레이션 모델 렌더"', 'alt="Render of the simulation model with legs and teleoperation master arms"'),
 ('<span class="feat-idx">SIM</span>시뮬레이션 모델', '<span class="feat-idx">SIM</span>Simulation model'),
 ('data-caption="SIM : 시뮬레이션 보행" aria-label="확대 보기: 시뮬레이션 보행"', 'data-caption="SIM : simulated walking" aria-label="Enlarge: simulated walking"'),
 ('alt="지형 맵 위에서 경로를 따라 걷는 휴머노이드 시뮬레이션"', 'alt="Humanoid simulation walking along a path on a terrain map"'),
 ('<span class="feat-idx">SIM</span>시뮬레이션 보행', '<span class="feat-idx">SIM</span>Simulated walking'),
 ('data-caption="01 : CAD - 하체 설계도면" aria-label="확대 보기: CAD - 하체 설계도면"', 'data-caption="01 : CAD - lower-body design drawings" aria-label="Enlarge: CAD lower-body design drawings"'),
 ('alt="하체 CAD 설계도면, 인체 오버레이와 관절별 상세"', 'alt="Lower-body CAD drawings with human overlay and per-joint details"'),
 ('<span class="feat-idx">01</span>CAD - 하체 설계도면', '<span class="feat-idx">01</span>CAD - lower-body design drawings'),
 ('data-caption="02 : 사람 외형 → 강화학습 → 프로토타입 → 하드웨어 설계 → Huphy 1.0" aria-label="확대 보기: 사람 외형에서 Huphy 1.0까지의 개발 과정"', 'data-caption="02 : human mesh → reinforcement learning → prototype → hardware design → Huphy 1.0" aria-label="Enlarge: development path from human mesh to Huphy 1.0"'),
 ('alt="사람 외형, 강화학습, 프로토타입, 하드웨어 설계, Huphy 1.0 배포까지의 개발 과정 5단계"', 'alt="Five development stages: human mesh, reinforcement learning, prototype, hardware design, Huphy 1.0 deployment"'),
 ('<span class="feat-idx">02</span>사람 외형 → 강화학습 → 프로토타입 → 하드웨어 설계 → Huphy 1.0', '<span class="feat-idx">02</span>Human mesh → reinforcement learning → prototype → hardware design → Huphy 1.0'),
 ('data-caption="03 : 하체 조립 완료" aria-label="확대 보기: 하체 조립 완료"', 'data-caption="03 : lower body assembled" aria-label="Enlarge: lower body assembled"'),
 ('alt="Huphy 1.0 하체 조립 완료, 세 각도"', 'alt="Assembled Huphy 1.0 lower body from three angles"'),
 ('<span class="feat-idx">03</span>하체 조립 완료', '<span class="feat-idx">03</span>Lower body assembled'),
 ('data-caption="04 : 가공 &amp; 조립 진행" aria-label="확대 보기: 가공 및 조립 진행"', 'data-caption="04 : machining &amp; assembly in progress" aria-label="Enlarge: machining and assembly in progress"'),
 ('alt="부품 가공 및 조립 진행 과정 4컷"', 'alt="Four shots of parts being machined and assembled"'),
 ('<span class="feat-idx">04</span>가공 &amp; 조립 진행', '<span class="feat-idx">04</span>Machining &amp; assembly in progress'),
 ('aria-label="이미지 확대 보기"', 'aria-label="Image viewer"'), ('aria-label="닫기"', 'aria-label="Close"'),
 # members
 ('<span class="m-name">신동엽</span>', '<span class="m-name">Dongyeop Shin</span>'),
 ('기구 H/W 설계, Policy 학습, 부품 제작 총괄', 'Mechanical hardware design, policy training, parts fabrication lead'),
 ('<span class="m-name">김진희</span>', '<span class="m-name">Jinhee Kim</span>'),
 ('전장 설계, 배선 및 전원 계통, 센서와 구동부 전기 연결 총괄', 'Electrical design, wiring and power systems, sensor and actuator electrical integration lead'),
 ('<span class="m-name">김연주</span>', '<span class="m-name">Yeonju Kim</span>'),
 ('토르소 내부 내장 및 배선 설계, 제작', 'Torso internal packaging and wiring design and fabrication'),
 ('<span class="m-name">이지양</span>', '<span class="m-name">Jiyang Lee</span>'),
 ('제어 및 하드웨어 제작 자문', 'Control and hardware fabrication advisor'),
 ('<span class="m-name">황찬희</span>', '<span class="m-name">Chanhee Hwang</span>'),
 ('액추에이터 제어 및 기립과 보행 제어 알고리즘 개발', 'Actuator control, standing and walking control algorithms'),
 ('<span class="m-name">노경록</span>', '<span class="m-name">Kyungrok Noh</span>'),
 ('<div class="m-team">Control, Environment, Learning</div>', '<div class="m-team">Control, Environment, Learning</div>'),
 ('<div class="m-task">시뮬레이션 모델 구성 및 학습</div>', '<div class="m-task">Simulation model setup and policy training</div>'),
 ('<span class="m-name">도영길</span>', '<span class="m-name">Yeonggil Do</span>'),
 ('<div class="m-task">액추에이터 제어</div>', '<div class="m-task">Actuator control</div>'),
 ('<span class="m-name">배주영</span>', '<span class="m-name">Juyoung Bae</span>'),
 ('<div class="m-task">Sim2Real 자문, 리워드 튜닝</div>', '<div class="m-task">Sim-to-real advising, reward tuning</div>'),
 ('<span class="m-name">고주현</span>', '<span class="m-name">Juhyun Ko</span>'),
 ('<div class="m-task">컨셉아트, 외형 디자인</div>', '<div class="m-task">Concept art, exterior design</div>'),
 ('<span class="m-name">한준택</span>', '<span class="m-name">Juntaek Han</span>'),
 ('<div class="m-task">현실 3D Mapping 및 분석</div>', '<div class="m-task">Real-world 3D mapping and analysis</div>'),
 ('<span class="m-name">홍성민</span>', '<span class="m-name">Seongmin Hong</span>'),
 ('<div class="m-task">험지 주행 알고리즘 개발</div>', '<div class="m-task">Rough-terrain navigation algorithm development</div>'),
 ('<span class="m-name">공지윤</span>', '<span class="m-name">Jiyoon Gong</span>'),
 ('<div class="m-task">센서 데이터 취득 및 주행 알고리즘 통합</div>', '<div class="m-task">Sensor data acquisition and navigation algorithm integration</div>'),
 ('<span class="m-name">서동우</span>', '<span class="m-name">Dongwoo Seo</span>'),
 ('다리 구동부 기구 설계 및 초기 제어 실험 참여', 'Leg drivetrain mechanical design, early control experiments'),
 ('<span class="m-name">이지원</span>', '<span class="m-name">Jiwon Lee</span>'),
 ('부품 조립 및 전장 배선 지원', 'Parts assembly and electrical wiring support'),
 ('<span class="m-name">황제연</span>', '<span class="m-name">Jeyeon Hwang</span>'),
 ('휴머노이드 외형 프로토타입, hull 디자인, 관절 위치와 형상 자문', 'Humanoid exterior prototype, hull design, advice on joint placement and form'),
 # media
 ('alt="서울대학교 교정에서 Huphy와 함께 촬영한 Human Pygmalion 팀"', 'alt="Human Pygmalion team with Huphy on the Seoul National University campus"'),
 ('서울대학교 공학전문대학원 - 2026.10.08', 'Graduate School of Engineering Practice, SNU - 2026.10.08'),
 ('서울대에서 탄생한 사람을 닮은 휴머노이드, 공존을 꿈꾸다', 'A Human-like Humanoid Born at SNU Dreams of Coexistence'),
 ('Human Pygmalion이 설계부터 제작, 제어까지 직접 완성한 풀사이즈 휴머노이드 Huphy의 개발 과정이 소개됐습니다. 서로 다른 전공의 팀원들이 175cm, 21자유도 로봇을 함께 만든 과정과, 실내를 넘어 험지와 산길까지 이동하는 로봇을 향한 다음 목표를 담았습니다.', 'The story follows Human Pygmalion as the team designed, built, and controlled the full-size humanoid Huphy from the ground up. It covers how members from different disciplines built a 175 cm, 21-DoF robot together, and their next goal: taking it beyond the lab onto rough terrain and mountain trails.'),
 ('>기사 읽기 ↗</a>', '>Read the article ↗</a>'),
 ('aria-label="Huphy 첫 보행 영상"', 'aria-label="Huphy first walking video"'),
 ('Huphy의 첫 연속 보행 테스트', 'Huphy\'s first continuous walking test'),
 ('aria-label="Huphy 보행 영상"', 'aria-label="Huphy walking video"'),
 ('보행 제어 개선 후 진행한 연속 주행 테스트', 'Continuous walking after improvements to the locomotion controller'),
 ('aria-label="Huphy 스쿼트 동작 영상"', 'aria-label="Huphy squatting video"'),
 ('전신 균형을 유지하며 수행한 스쿼트 동작', 'A squatting motion while maintaining full-body balance'),
 ('aria-label="Huphy 경사면 등판 영상"', 'aria-label="Huphy incline climbing video"'),
 ('경사면에서 보행 안정성과 미끄러짐 확인을 위한 등반 테스트', 'A climbing test to check walking stability and slipping on an incline'),
 # footer
 ('aria-label="Autonomous Robot Intelligence Lab 홈페이지"', 'aria-label="Autonomous Robot Intelligence Lab website"'),
 ('alt="ARIL 로고"', 'alt="ARIL logo"'),
 ('aria-label="서울대학교 RISE 사업단 홈페이지"', 'aria-label="Seoul National University RISE program website"'),
 ('<div class="foot-card-sub">서울대학교 자율로봇지능 연구실</div>', '<div class="foot-card-sub">Seoul National University</div>'),
 ('alt="서울대학교 로고"', 'alt="Seoul National University logo"'),
 ('alt="서울과학기술대학교 로고"', 'alt="Seoul National University of Science and Technology logo"'),
 ('alt="서울과학기술대학교 창업지원단 로고"', 'alt="SeoulTech Startup Support Foundation logo"'),
 ('aria-label="POWERCRAFT 홈페이지"', 'aria-label="POWERCRAFT website"'),
 ('alt="POWERCRAFT 로고"', 'alt="POWERCRAFT logo"'),
 ('<p>Location : 서울대학교 36동 212호, 자율로봇지능 연구실 (ARILab)<br>서울특별시 관악구 관악로 1</p>',
  '<p>Location : Room 212, Building 36, Seoul National University (ARIL)<br>1 Gwanak-ro, Gwanak-gu, Seoul, Korea</p>'),
 # language toggle + hreflang
 ('<a class="nav-lang" href="en/">EN</a>', '<a class="nav-lang" href="../">KO</a>'),
 ('<link rel="alternate" hreflang="ko" href="https://human-pygmalion.github.io/">\n<link rel="alternate" hreflang="en" href="https://human-pygmalion.github.io/en/">\n<link rel="canonical" href="https://human-pygmalion.github.io/">',
  '<link rel="alternate" hreflang="ko" href="https://human-pygmalion.github.io/">\n<link rel="alternate" hreflang="en" href="https://human-pygmalion.github.io/en/">\n<link rel="canonical" href="https://human-pygmalion.github.io/en/">'),
]
out = src
for row in T:
    ko, en = row[0], row[1]
    want = row[2] if len(row) > 2 else 1
    n = out.count(ko)
    if n != want:
        sys.exit(f'ABORT: expected {want} match(es), got {n}: {ko[:70]}')
    out = out.replace(ko, en)
# shared assets live one level up
out = re.sub(r'(src|poster|href)="assets/', r'\1="../assets/', out)
out = out.replace("url('assets/", "url('../assets/")
left = re.findall(r'[가-힣]+', out)
if left:
    sys.exit(f'ABORT: Korean text left untranslated: {left[:10]}')
(ROOT / 'en' / 'index.html').write_text(out, encoding='utf-8')
print('wrote en/index.html', len(out))
