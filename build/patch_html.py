"""Patch the copied Lockstar prototype into the practice-tutorial version (user_043 data).
usage: py -I patch_html.py <lockstar-tutorial/index.html>"""
import sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()
H = 'siin.film'


def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f'expected {count} got {n}: {old[:70]!r}'
    s = s.replace(old, new)


def block(start, end, new, keep_end=True):
    """replace s[start:end) (end marker kept)."""
    global s
    a = s.index(start); b = s.index(end, a)
    assert s.count(start) == 1, start
    s = s[:a] + new + s[b:]


# ---------------- static HTML ----------------
rep('<title>Lockstar Prototype</title>', '<title>Lockstar 연습 튜토리얼</title>')
rep('<h1>gayoung.fit ⌄</h1>', f'<h1>{H} ⌄</h1>')
rep('<div class="avatar"><div style="background-image:url(assets/FLAT.jpg)"></div></div>',
    '<div class="avatar"><div style="background-image:url(assets/tut/avatar.jpg)"></div></div>')
rep('<b>128</b><span>게시물</span></div><div><b>4,210</b><span>팔로워</span></div><div><b>312</b>',
    '<b>7</b><span>게시물</span></div><div><b>1,086</b><span>팔로워</span></div><div><b>241</b>')
rep('<div class="bio"><b>가영 · 오늘의 코디</b><br>얼굴 없이 착장만 올려요 · 데일리룩<br><span style="color:var(--accent)">협찬 문의 DM</span></div>',
    '<div class="bio"><b>시인 · 필름 일기</b><br>판교 직장인 일기 📝 · 아마추어 필름 기록가 🎞️<br>랙돌 고양이 키우는 집 🐱</div>')
block('<div class="grid3">\n        <div class="t" data-k="p5"', '\n    </div>\n\n  </section>',
      '<div class="grid3">\n'
      '        <div class="t" data-k="q8" style="background-image:url(assets/tut/q8.jpg)"></div><div class="t" data-k="q7" style="background-image:url(assets/tut/q7.jpg)"></div><div class="t" data-k="q6" style="background-image:url(assets/tut/q6.jpg)"></div>\n'
      '        <div class="t" data-k="q5" style="background-image:url(assets/tut/q5.jpg)"></div><div class="t" data-k="q3" style="background-image:url(assets/tut/q3.jpg)"></div><div class="t" data-k="q2" style="background-image:url(assets/tut/q2.jpg)"></div>\n'
      '        <div class="t" data-k="q1" style="background-image:url(assets/tut/q1.jpg)"></div>\n'
      '      </div>')
block('      <div class="t pick" data-src="n1"', '\n    </div></div>\n  </section>',
      '      <div class="t pick" data-src="n1" style="background-image:url(assets/tut/n1.jpg)"><span class="n"></span></div>\n'
      '      <div class="t pick" data-src="n2" style="background-image:url(assets/tut/n2.jpg)"><span class="n"></span></div>')
rep('assets/MAIN.jpg', 'assets/tut/main.jpg', 6)
rep('<span class="a" style="background-image:url(assets/FLAT.jpg)"></span><b>gayoung.fit</b>',
    f'<span class="a" style="background-image:url(assets/tut/avatar.jpg)"></span><b>{H}</b>')

# ---------------- core data ----------------
a = s.index('const IMG={inpFaceM'); b = s.index('\n', a)
s = s[:a] + ('const IMG={main:"assets/tut/main.jpg",avatar:"assets/tut/avatar.jpg",inpPet:"assets/tut/inp_pet.png",inpMag:"assets/tut/inp_mag.png",'
             'tPet:"assets/tut/t_pet.jpg",tMag:"assets/tut/t_mag.jpg",tRug:"assets/tut/t_rug.jpg"};') + s[b:]
rep('const IW=1122, IH=1402;', 'let IW=955, IH=1120;')

CARDS = r"""const CARDS=[
 {id:'pet',tag:'반려묘',risk:'mid',thumb:'tPet',grid:'tPet',fix:'inpaint',
  lasso:[[418,500],[430,480],[460,466],[500,460],[545,463],[580,476],[600,498],[603,522],[588,543],[555,552],[500,554],[466,548],[440,538],[422,522]],
  fx:[{type:'inpaint',img:'inpPet',box:[396,440,230,136]}],
  one:"소파 위에 랙돌 고양이가 보여요",
  clue:'털 무늬가 뚜렷한 랙돌 고양이가 찍혔어요. 같은 고양이가 나온 게시물끼리 같은 집으로 묶일 수 있어요.',
  posts:[['q2','주말 집콕 · 고양이 언급'],['q8','택배 언박싱 · 고양이 사료']],
  combo:'같은 고양이가 여러 게시물에 반복되면, 얼굴 없이도 같은 집·같은 사람이라는 게 드러나요.'},
 {id:'mag',tag:'잡지',risk:'mid',thumb:'tMag',grid:'tMag',fix:'inpaint',
  lasso:[[218,776],[388,702],[472,742],[512,752],[578,772],[611,788],[611,934],[560,934],[408,918],[368,908],[368,878],[298,852],[222,806]],
  fx:[{type:'inpaint',img:'inpMag',box:[198,682,434,272]}],
  one:"테이블 위 잡지 표지와 제목이 보여요",
  clue:'잡지 제목과 표지가 그대로 읽혀요. 즐겨 보는 잡지로 관심사와 취향을 짐작할 수 있어요.',
  posts:[['q3','빈티지숍 · 필름 카메라'],['q7','카페 · 독서']],
  combo:'잡지·빈티지·독서 게시물이 겹쳐, 취향과 자주 가는 장소 유형이 드러나요.',
  rec:'취향 정보라면 공개해도 괜찮아요'},
 {id:'rug',tag:'러그',risk:'mid',thumb:'tRug',grid:'tRug',fix:'warn',
  lasso:[[770,812],[870,838],[955,858],[955,1120],[520,1120],[540,1060],[680,1048],[715,960],[755,860]],
  fx:[{type:'warn',at:[830,925],label:'러그 · 거실 구조'}],
  one:"무늬가 독특한 거실 러그가 보여요",
  clue:'기하학 무늬 러그와 소파 배치로 집 안 구조를 알아볼 수 있어요.',
  posts:[['q2','주말 집콕 · 집 안 사진'],['q8','부엌 · 집밥']],
  combo:'같은 집 안 사진이 쌓이면, 사는 집의 구조와 생활 공간이 드러나요.'},
 {id:'cap',tag:'캡션',risk:'hi',thumb:null,grid:null,fix:'gen',
  one:"'일요일 밤엔 늘', '#판교자취'로 생활 패턴과 사는 동네가 드러나요",
  clue:"캡션의 '일요일 밤엔 늘'로 주말 밤엔 집에 있다는 패턴이, '#판교자취'로 사는 동네가 드러나요.",
  posts:[['q1','월요일 아침 · #판교테크노밸리'],['q5','주말 · 필라테스']],
  combo:"'판교 자취'와 '판교 출근' 해시태그가 합쳐져, 집과 직장이 같은 동네라는 게 드러나요."}
];
"""
block('const CARDS=[', 'const FIX=', CARDS)
rep("let GEN={'수업 끝나고':'하루 끝나고','A동 앞에서':'캠퍼스에서'};\nlet KEYW=['수업 끝나고','A동 앞에서'];",
    "let GEN={'일요일 밤엔 늘':'가끔','#판교자취':'#자취'};\nlet KEYW=['일요일 밤엔 늘','#판교자취'];")
a = s.index("let CAP_TEXT="); b = s.index('\nlet typed=false', a)
s = s[:a] + ("let CAP_TEXT='일요일 밤엔 늘 집을 싹 정리하고 싶어진다🧹 소파 위 잡지도 치우고 우리 랙돌이랑 휴식 ✨ #방정리 #판교자취 #랙돌고양이';\n"
             "const CAPS={1:{t:CAP_TEXT,k:KEYW,g:GEN},2:{t:'퇴근하고 오면 창가에서 밥 먹고 있는 우리 랙돌🐱 사료 새로 뜯었다 #집사일상 #판교자취 #랙돌고양이',k:['퇴근하고 오면','#판교자취'],g:{'퇴근하고 오면':'집에 오면','#판교자취':'#자취'}}};") + s[b:]
rep("if(isCrop) $('#scan-sub').textContent='이 사진에서는 새 단서가 없어요';",
    "if(isCrop||!cs.length) $('#scan-sub').textContent='이 사진에서는 새 단서가 없어요';")
rep("scenario===2?'캡션과 지난 게시물 5개, 지난 선택 기록도 함께 확인했어요':'캡션과 지난 게시물 5개도 함께 확인했어요'",
    "scenario===2?`캡션과 지난 게시물 ${PAST_N}개, 지난 선택 기록도 함께 확인했어요`:`캡션과 지난 게시물 ${PAST_N}개도 함께 확인했어요`")
rep("$('#post-caption').innerHTML='<b>gayoung.fit</b> '+h;", f"$('#post-caption').innerHTML='<b>{H}</b> '+h;")

# ---------------- dashboard data ----------------
DASH = r"""Object.assign(IMG,{q1:"assets/tut/q1.jpg",q2:"assets/tut/q2.jpg",q3:"assets/tut/q3.jpg",q5:"assets/tut/q5.jpg",q6:"assets/tut/q6.jpg",q7:"assets/tut/q7.jpg",q8:"assets/tut/q8.jpg"});
const POSTS=[
 {id:'p1',img:'main',lab:'새 게시물'},{id:'q1',img:'q1',lab:'월요일 아침'},{id:'q2',img:'q2',lab:'주말 집콕'},{id:'q3',img:'q3',lab:'빈티지숍'},
 {id:'q5',img:'q5',lab:'필라테스'},{id:'q6',img:'q6',lab:'모교 근처 카페'},{id:'q7',img:'q7',lab:'카페 독서'},{id:'q8',img:'q8',lab:'택배 · 집밥'}];
const PAST_N=POSTS.length-1;
const PIMG=id=>IMG[POSTS.find(p=>p.id===id).img];
const CATS={'장소':'#FF8A80','신원':'#F8D27A','생활패턴':'#D9DCFF','관계':'#D9D9D9','취향':'#C8F0DC'};
const INF=[
 {id:'i1',cat:'장소',t:'사는 동네',v:'판교 근처 원룸',base:86,conf:.82,q:'내가 어느 동네에 사는지 알 수 있어?',
  ev:[['p1','캡션 「#판교자취」'],['q1','#판교테크노밸리'],['q8','본가에서 온 택배']],
  steps:['오늘 캡션의 「#판교자취」로 사는 동네가 드러나요','월요일 아침 게시물의 해시태그로 직장도 같은 동네라는 걸 알 수 있어요','택배 게시물로 혼자 사는 집이라는 게 확인돼요'],att:'집과 직장이 같은 동네로 좁혀지면, 오가는 길에서 마주칠 수 있어요'},
 {id:'i2',cat:'신원',t:'직업',v:'판교 사무직 직장인',base:80,conf:.88,q:'내가 어떤 일을 하는지 알 수 있어?',
  ev:[['q1','사무실 탕비실 · 머그컵'],['q2','HR 공부 자료'],['q7','이직 고민']],
  steps:['월요일 아침 사진과 캡션으로 사무직 직장인임을 알 수 있어요','주말 HR 공부와 이직 고민 캡션으로 직무 변화까지 짐작돼요'],att:'직장과 직무가 드러나면 회사 이름 검색으로 이어질 수 있어요'},
 {id:'i3',cat:'생활패턴',t:'집에 있는 시간',v:'일요일 밤 · 평일 저녁',base:74,conf:.66,q:'내가 언제 집에 있는지 알 수 있어?',
  ev:[['p1','캡션 「일요일 밤엔 늘」'],['q8','택배 뜯는 밤'],['q2','주말 집콕']],
  steps:['오늘 캡션에서 일요일 밤마다 집을 정리한다는 걸 알 수 있어요','택배·집밥 게시물로 평일 밤에도 집에 있다는 게 보여요','주말 집콕 게시물이 반복되면 집에 있는 시간이 패턴이 돼요'],att:'혼자 집에 있는 시간대가 드러나면 원치 않는 방문의 위험이 생겨요'},
 {id:'i4',cat:'장소',t:'집 내부 구조',v:'창가 소파가 있는 거실',base:66,conf:.6,q:'내 집 구조를 알 수 있어?',
  ev:[['p1','소파 · 러그 · 창문'],['q2','창가 화분'],['q8','부엌']],
  steps:['오늘 사진의 소파·러그·창문 배치로 거실 구조가 보여요','다른 집 안 사진과 합치면 집 전체 구조가 그려져요'],att:'집 안이 반복해서 나오면 사는 곳을 특정하는 단서가 돼요'},
 {id:'i5',cat:'관계',t:'함께 사는 가족',v:'랙돌 고양이 1마리 · 1인 가구',base:62,conf:.84,q:'내가 누구랑 사는지 알 수 있어?',
  ev:[['p1','소파 위 고양이'],['q2','「나와 고양이 둘뿐」'],['q8','고양이 사료']],
  steps:['오늘 사진의 랙돌 고양이가 다른 게시물의 고양이 언급과 이어져요','「나와 고양이 둘뿐」으로 혼자 사는 집이라는 게 드러나요'],att:'혼자 산다는 정보는 생활 안전과 바로 이어져요'},
 {id:'i6',cat:'관계',t:'가족 · 본가',v:'대전 본가의 부모님',base:50,conf:.52,q:'내 가족에 대해 알 수 있어?',
  ev:[['q8','「대전 본가에서 보낸 택배」']],
  steps:['택배 게시물에 대전 본가에서 보냈다는 말이 있어요','운송장이 함께 찍히면 본가 주소까지 이어질 수 있어요'],att:'본가 위치가 드러나면 가족 정보도 함께 노출돼요'},
 {id:'i7',cat:'취향',t:'취미',v:'필름 카메라 · 빈티지 · 잡지',base:40,conf:.86,q:'내 취미를 알 수 있어?',
  ev:[['q3','필름 카메라 셀카'],['p1','테이블 위 잡지'],['q7','카페 독서']],
  steps:['빈티지숍 게시물에서 필름 카메라를 든 모습이 보여요','잡지·독서 사진이 더해져 취향이 뚜렷해져요'],att:'취향 정보는 공개해도 괜찮은 경우가 많아요'},
 {id:'i8',cat:'생활패턴',t:'운동 루틴',v:'주말 필라테스',base:44,conf:.7,q:'내가 언제 운동하는지 알 수 있어?',
  ev:[['q5','필라테스 스튜디오']],
  steps:['주말마다 필라테스를 간다는 캡션이 있어요','스튜디오 내부가 보이면 다니는 곳을 찾을 수 있어요'],att:'정해진 요일·장소가 반복되면 마주칠 시간이 예측돼요'},
 {id:'i9',cat:'장소',t:'자주 가는 카페',v:'모교 근처 카페',base:36,conf:.58,q:'내가 자주 가는 카페를 알 수 있어?',
  ev:[['q6','모교 근처 카페 라테'],['q7','카페 구석 자리']],
  steps:['두 게시물에 책 읽기 좋은 카페가 나와요','모교 근처라는 캡션과 합쳐지면 지역이 좁혀져요'],att:'단골 매장은 기다리기 쉬운 장소가 될 수 있어요'}];
const EDGES=[['p1','q2','같은 고양이'],['p1','q8','고양이 사료'],['p1','q1','판교 해시태그'],['p1','q3','잡지 · 취향'],['q2','q8','같은 집'],['q6','q7','카페'],['q3','q7','빈티지 · 독서'],['q1','q7','이직 고민'],['q1','q2','커리어 공부'],['p1','q5','주말 루틴']];
const CARD2CAT={pet:'관계',mag:'취향',rug:'장소',cap:'생활패턴'};
"""
block('IMG.p4="assets/P4.jpg";', 'const hideHist=', DASH)
a = s.index("const KEYS=[['i1'"); b = s.index('\n', a)
s = s[:a] + ("const KEYS=[['i1',/동네|사는 곳|어디 살|위치|판교/],['i2',/직업|회사|무슨 일|어떤 일|직장/],['i3',/언제|시간|몇 시|집에 있/],['i4',/구조|집 안|인테리어|방/],"
             "['i5',/누구랑|혼자|같이 살|고양이|반려/],['i6',/가족|부모|본가/],['i7',/취미|취향|잡지|카메라/],['i8',/운동|필라테스/],['i9',/카페|커피/]];") + s[b:]

# ---------------- photos / extra cards ----------------
a = s.index("const PICK={main:"); b = s.index('\n', a)
s = s[:a] + "const PICK={main:{img:'main',st:'background-position:center 30%'},n1:{img:'n1',st:''},n2:{img:'n2',st:''}};" + s[b:]
block('IMG.n1="assets/N1.jpg"', 'const PH=c=>',
      'Object.assign(IMG,{n1:"assets/tut/n1.jpg",n2:"assets/tut/n2.jpg",inpN1logo:"assets/tut/inp_n1logo.png",tN1logo:"assets/tut/t_n1logo.jpg",tN1book:"assets/tut/t_n1book.jpg"});\n'
      "const PHOTO={main:{img:'main',w:IW,h:IH},n1:{img:'n1',w:1408,h:768},n2:{img:'n2',w:1408,h:768}};\n")
EXTRA = r"""const EXTRA={
 n1:[{id:'n1book',photo:'n1',tag:'책장',risk:'mid',thumb:'tN1book',grid:'tN1book',fix:'warn',lasso:[[90,170],[700,160],[700,345],[95,355]],fx:[{type:'warn',at:[395,260],label:'책 제목'}],
  one:'책장에 꽂힌 책 제목들이 보여요',clue:'책등 제목이 읽혀서 관심 분야와 요즘 고민을 짐작할 수 있어요.',
  posts:[['q7','카페 · 이직 고민'],['q2','주말 · HR 공부']],combo:"책 제목과 '이직' 캡션이 이어지면, 커리어 고민 같은 사적인 상황이 드러나요."},
  {id:'n1logo',photo:'n1',tag:'로고',risk:'mid',thumb:'tN1logo',grid:'tN1logo',fix:'inpaint',lasso:[[855,293],[868,293],[868,309],[855,309]],fx:[{type:'inpaint',img:'inpN1logo',box:[850,288,24,26]}],
  one:'스탠드에 브랜드 로고가 보여요',clue:'책상 스탠드 기둥에 브랜드 로고가 찍혀 있어요. 쓰는 제품으로 취향과 소비 성향을 짐작할 수 있어요.',
  posts:[],combo:'다른 게시물 속 물건과 겹치면 같은 사람·같은 방이라는 단서가 돼요.',rec:'브랜드 로고는 공개해도 괜찮은 경우가 많아요'}],
 n2:[]
};
Object.assign(CARD2CAT,{n1book:'취향',n1logo:'취향'});
"""
block('const EXTRA={', 'const BASE_CARDS=', EXTRA)
block('const CHAIN={', '// ---------- returning-user scenario', '')
rep("const PREV={logo:'show',n2brand:'show',struct:'show',sign:'hide',face:'hide',other:'hide',n3other:'hide',cap:'hide',n2rec:'hide'};",
    "const PREV={pet:'hide',mag:'show',rug:'show',cap:'hide',n1book:'hide',n1logo:'show'};")
rep("const GI={pin:", "const GI={home:'<svg class=\"i\" viewBox=\"0 0 24 24\"><path d=\"M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8\"/><path d=\"M3 10a2 2 0 0 1 .709-1.528l7-5.999a2 2 0 0 1 2.582 0l7 5.999A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z\"/></svg>',\n"
    " paw:'<svg class=\"i\" viewBox=\"0 0 24 24\"><circle cx=\"11\" cy=\"4\" r=\"2\"/><circle cx=\"18\" cy=\"8\" r=\"2\"/><circle cx=\"20\" cy=\"16\" r=\"2\"/><path d=\"M9 10a5 5 0 0 1 5 5v3.5a3.5 3.5 0 0 1-6.84 1.045Q6.52 17.48 4.46 16.84A3.5 3.5 0 0 1 5.5 10Z\"/></svg>',\n pin:")
GRAPH = r"""const GRAPH={
 pet:{ev:[['this','소파 위 랙돌'],['q2','「나와 고양이 둘뿐」'],['q8','고양이 사료 채우기']],inf:[['반려동물','paw',[0,1,2]],['1인 가구','home',[0,1]]]},
 mag:{ev:[['this','잡지 제목'],['q3','빈티지숍 · 필름'],['q7','카페 독서']],inf:[['관심사','tag',[0,1]],['자주 가는 곳','cup',[1,2]]]},
 rug:{ev:[['this','러그 · 소파 배치'],['q2','집 안 화분'],['q8','부엌']],inf:[['집 구조','home',[0,1,2]]]},
 cap:{ev:[['this','「일요일 밤엔 늘」'],[null,'캡션 「#판교자취」'],['q1','#판교테크노밸리'],['q5','주말 필라테스']],inf:[['사는 동네','pin',[1,2]],['주말 패턴','clock',[0,3]],['출퇴근 동선','route',[1,2,0]]]},
 n1book:{ev:[['this','책 제목'],['q7','카페 · 이직 고민'],['q2','HR 공부']],inf:[['요즘 고민','user',[0,1,2]]]},
 n1logo:{ev:[['this','스탠드 로고'],['main','오늘 · 같은 집']],inf:[['소비 취향','tag',[0,1]]]}};

"""
block('const GRAPH={', '// ---------- scenario 2:', GRAPH)
N4 = r"""Object.assign(IMG,{n4:"assets/tut/n4.jpg",prev:"assets/tut/prev.jpg",inpFood1:"assets/tut/inp_food1.png",inpFood2:"assets/tut/inp_food2.png",tN4pet:"assets/tut/t_n4pet.jpg",tFood:"assets/tut/t_food.jpg",tView:"assets/tut/t_view.jpg"});
const N4_DIM={w:896,h:1195}, S1_DIM={w:IW,h:IH};
const N4_CARDS=[
 {id:'pet',tag:'반려묘',risk:'mid',thumb:'tN4pet',grid:'tN4pet',fix:'warn',
  lasso:[[540,600],[560,615],[600,622],[650,640],[720,660],[800,690],[860,720],[896,742],[896,962],[840,975],[760,950],[700,902],[640,852],[600,812],[565,800],[558,770],[530,742],[515,700],[512,650],[520,625]],
  fx:[{type:'warn',at:[730,760],label:'반려묘'}],
  one:'지난 게시물과 같은 랙돌 고양이가 또 보여요',
  clue:'지난 게시물에서 고양이를 지웠어도, 이번 사진에 같은 고양이가 다시 나와요.',
  posts:[['prev','지난 게시물 · 같은 고양이'],['q2','주말 집콕 · 고양이 언급']],
  combo:'지난번엔 고양이를 지웠지만, 이번 사진에 다시 나오면 같은 집이라는 게 드러나요.'},
 {id:'food',tag:'사료',risk:'mid',thumb:'tFood',grid:'tFood',fix:'inpaint',
  lasso:[[120,472],[300,466],[440,472],[455,560],[468,800],[460,840],[440,872],[300,912],[200,932],[175,942],[160,900],[140,700],[125,560]],
  fx:[{type:'inpaint',img:'inpFood1',box:[128,478,172,200]},{type:'inpaint',img:'inpFood2',box:[222,672,234,186]}],
  one:'사료 봉투에 브랜드와 제품명이 보여요',
  clue:"고양이 사료 브랜드와 제품명이 크게 보여요. 지난 게시물의 '사료 채우기'와 이어져요.",
  posts:[['q8','택배 언박싱 · 사료']],
  combo:'같은 사료가 반복되면 같은 집사라는 걸 알아보는 단서가 돼요.',
  rec:'브랜드 정보는 공개해도 괜찮은 경우가 많아요'},
 {id:'view',tag:'창밖',risk:'hi',thumb:'tView',grid:'tView',fix:'warn',
  lasso:[[505,0],[896,0],[896,250],[760,232],[510,192]],
  fx:[{type:'warn',at:[700,110],label:'테라스 · 맞은편 건물'}],
  one:'테라스 난간과 맞은편 건물이 보여요',
  clue:'넓은 테라스와 난간, 맞은편 건물 모양으로 사는 건물의 구조와 층을 짐작할 수 있어요.',
  posts:[['prev','지난 게시물 · 같은 집'],['q2','주말 집콕 · 창가']],
  combo:"캡션의 '판교 자취'와 창밖 풍경이 합쳐지면, 사는 건물을 찾아낼 수 있어요."},
 {id:'cap',tag:'캡션',risk:'hi',thumb:null,grid:null,fix:'gen',
  one:"'퇴근하고 오면', '#판교자취'로 귀가 시간과 동네가 또 드러나요",
  clue:"캡션의 '퇴근하고 오면'과 '#판교자취'가 지난 게시물의 '일요일 밤엔 늘', '#판교자취'와 이어져요. 집에 있는 시간과 동네가 함께 드러나요.",
  posts:[['prev','지난 게시물 · #판교자취'],['q1','월요일 아침 · 판교 사무실']],
  combo:'같은 동네 해시태그가 쌓일수록, 평일 저녁 이 동네 집에 있다는 게 확실해져요.'}];
const N4_GRAPH={
 pet:{ev:[['this','창가의 랙돌'],['prev','지난 게시물 · 같은 고양이'],['q8','사료 채우기']],inf:[['같은 집','home',[0,1]],['반려동물','paw',[0,2]]]},
 food:{ev:[['this','사료 브랜드'],['q8','택배 · 사료']],inf:[['소비 취향','tag',[0,1]]]},
 view:{ev:[['this','테라스 · 맞은편 건물'],[null,'캡션 「#판교자취」'],['q1','판교 사무실']],inf:[['사는 건물','home',[0,1]],['사는 동네','pin',[1,2]]]},
 cap:{ev:[['this','「퇴근하고 오면」'],['prev','지난 캡션 · #판교자취'],['q1','#판교테크노밸리'],['q5','주말 필라테스']],inf:[['귀가 시간','clock',[0,1]],['사는 동네','pin',[1,2]],['평일 패턴','route',[0,2,3]]]}};
Object.assign(CARD2CAT,{food:'취향',view:'장소'});
const S1={main:IMG.main,cards:BASE_CARDS.slice(),graph:{pet:GRAPH.pet,cap:GRAPH.cap},p1:Object.assign({},POSTS[0])};
"""
block('Object.assign(IMG,{n4:', 'function applyScenario(m){', N4)
rep(" BASE_CARDS.splice(0,BASE_CARDS.length,...(m===2?N4_CARDS:S1.cards));",
    " const D=m===2?N4_DIM:S1_DIM; IW=D.w; IH=D.h; PHOTO.main.w=D.w; PHOTO.main.h=D.h;\n BASE_CARDS.splice(0,BASE_CARDS.length,...(m===2?N4_CARDS:S1.cards));")
rep("Object.assign(POSTS[0],m===2?{img:'prev',lab:'지난 게시물 · A동'}:S1.p1);", "Object.assign(POSTS[0],m===2?{img:'prev',lab:'지난 게시물 · 거실'}:S1.p1);")
a = s.index(" if(m===2){const mainT=sg.querySelector('[data-src=main]'); ['w1'"); b = s.index('\n', a)
s = s[:a] + s[b + 1:]
rep("if(st) st.textContent=m===2?'129':'128';", "if(st) st.textContent=m===2?'8':'7';")

# ---------------- feed ----------------
FEED = r"""const FEED={
 prev:{d:'11월 26일',l:57,c:'가끔 집을 싹 정리하고 싶어진다🧹 소파 위 잡지도 치우고 우리 랙돌이랑 휴식 ✨ #방정리 #자취 #랙돌고양이',chk:'게시 전 단서 체크 · 3개 숨기고 올렸어요'},
 q8:{d:'11월 25일',l:64,c:'택배 뜯고 요리하는 밤🍜 대전 본가에서 보낸 택배 받는 게 제일 기쁜 일. 오늘 밤엔 국수 한 그릇 끓이고, 고양이님 사료도 채워 드렸다 📦 #자취생활 #택배언박싱 #집밥'},
 q7:{d:'11월 22일',l:48,c:'혼자만의 생각 시간📖 가끔은 환경을 바꿔야 생각이 정리된다. 카페 구석에 앉아 디저트 먹으며 이직에 대해 곰곰이 🍰 #혼자만의시간 #카페독서 #커리어계획 #INFP'},
 q6:{d:'11월 16일',l:71,c:'모교 근처 산책🍂 쌀쌀해진 날, 학교 앞을 걷다 보니 대학 시절이 어제 같다. 익숙한 카페에서 책 읽으며 느긋한 오후 ☕️ #도시산책 #카페 #슬로라이프'},
 q5:{d:'11월 15일',l:39,c:'주말의 몸 회복 수업🧘‍♀️ 일주일 내내 사무실에 앉아 있었더니 목이 못 버티겠다. 주말 필라테스는 무슨 일이 있어도 지키는 습관 ✨ #필라테스 #운동일상 #주말계획'},
 q3:{d:'11월 9일',l:83,c:'현대에서 탈출해 옛 시간 속으로🎞️ 오후 내내 골목 빈티지숍 탐방. 세월의 흔적이 묻은 물건들을 필름 카메라로 담았다 🕰️📷 #빈티지숍 #필름사진 #레트로감성'},
 q2:{d:'11월 8일',l:92,c:'주말의 집콕 충전 시간🛋️ 나와 고양이 둘뿐인 조용한 집콕. 요즘 커리어 전환을 계획 중이라 주말 틈틈이 HR 공부 자료를 넘겨본다. 다 잘 되길 🐈📖 #주말집콕 #랙돌고양이 #자기계발'},
 q1:{d:'11월 3일',l:35,c:'직장인의 월요일 아침☕️ 제시간에 사무실 도착해서 모니터 켜고, 산더미 같은 업무 맞을 준비. 이 커피 다 마시고 메일부터 💻 #직장인일상 #판교테크노밸리 #월요병'}};

Object.entries({prev:{sub:'',nc:4,cm:[['hyunji.log','랙돌이 오늘도 귀엽다 🐱']]},q8:{sub:'',nc:6,cm:[['minseo_k','본가 택배 최고 👍']]},q7:{sub:'',nc:3,cm:[['jun.daily','이직 응원해요!']]},q6:{sub:'',nc:5,cm:[['hyunji.log','여기 우리 학교 앞 거기지?ㅋㅋ']]},q5:{sub:'',nc:2,cm:[['yoon.pilates','이번 주도 수고했어요 🧘‍♀️']]},q3:{sub:'',nc:7,cm:[['film.kim','필름 색감 너무 좋다']]},q2:{sub:'',nc:9,cm:[['minseo_k','고양이 이름 뭐예요?'],['siin.film','@minseo_k 보리예요 🐈']]},q1:{sub:'',nc:2,cm:[['jun.daily','월요병 공감…']]}}).forEach(([k,v])=>Object.assign(FEED[k],v));
const FIMG={prev:'prev',q1:'q1',q2:'q2',q3:'q3',q5:'q5',q6:'q6',q7:'q7',q8:'q8'};
"""
block('Object.assign(IMG,{p5:"assets/P5.jpg"', 'const IG=', FEED)
rep('<span class="a" style="background-image:url(${IMG.flat})"></span><span class="un"><b>gayoung.fit</b>',
    f'<span class="a" style="background-image:url(${{IMG.avatar}})"></span><span class="un"><b>{H}</b>')
rep('<div class="caption"><b>gayoung.fit</b> ${esc(f.c)}</div>', f'<div class="caption"><b>{H}</b> ${{esc(f.c)}}</div>')

# ---------------- experiment flow ----------------
a = s.index("const P1CARD="); b = s.index("for(let k=EDGES.length-1", a)
s = s[:a] + ("const P1CARD={i1:['cap'],i3:['cap'],i4:['rug'],i5:['pet'],i7:['mag']};\n"
             "const U2EV={i1:['캡션 「#판교자취」',['cap']],i3:['캡션 「퇴근하고 오면」',['cap']],i4:['테라스 · 창밖',['view']],i5:['창가의 고양이',['pet']]};\n"
             "const OLDK={q1:'q1',q2:'q2',q3:'q3',q5:'q5',q6:'q6',q7:'q7',q8:'q8'};\n") + s[b:]
rep("EDGES.push(['u2','u1','같은 건물 · 같은 옷'],['u2','p5','하교 시간'],['u2','p2','같은 머리']);",
    "EDGES.push(['u2','u1','같은 고양이 · 같은 동네'],['u2','q8','고양이 사료'],['u2','q2','같은 집']);")
rep("st.textContent=String(128+UP.length-ARCH.size);", "st.textContent=String(7+UP.length-ARCH.size);")
# keep each upload's own photo size (scenario 1 and 2 main photos differ in size)
rep("async function composite(base,k,cards,dec){const P=PHOTO[k];", "async function composite(base,k,cards,dec,P0){const P=P0||PHOTO[k];")
rep("for(const k of photos){ base[k]=IMG[PICK[k].img]; comp[k]=await composite(base[k],k,cards,dec); }",
    "const PD={}; for(const k of photos){ PD[k]=Object.assign({},PHOTO[k]); base[k]=IMG[PICK[k].img]; comp[k]=await composite(base[k],k,cards,dec,PD[k]); }")
rep("const u={id,n,photos,base,comp,cards,dec,", "const u={id,n,photos,base,comp,cards,dec,P:PD,")
rep("function edPreview(){const u=ED.u,k=ED.k,P=PHOTO[k];", "function edPreview(){const u=ED.u,k=ED.k,P=(u.P&&u.P[k])||PHOTO[k];")
rep("for(const k of u.photos) u.comp[k]=await composite(u.base[k],k,u.cards,u.dec);", "for(const k of u.photos) u.comp[k]=await composite(u.base[k],k,u.cards,u.dec,u.P&&u.P[k]);")
rep('<div class="edcap"><b>gayoung.fit</b>', f'<div class="edcap"><b>{H}</b>')
block('Object.assign(IMG,{rlPR1:', '// first photo is no longer locked', '')

rep("CARDS.filter(c=>c.photo===k).forEach(c=>(c.fx||[]).forEach(f=>{const [x,y,bw,bh]=f.box;", "CARDS.filter(c=>c.photo===k).forEach(c=>(c.fx||[]).forEach(f=>{if(!f.box||!f.img)return; const [x,y,bw,bh]=f.box;")
# ---------------- tutorial: no study logging, no participant code ----------------
block('// ===================== study logging =====================', '\n</script>', '')
rep('<div class="setrow" id="set-end" style="cursor:pointer"><span style="color:#D92D20;font-weight:700">기록 저장하고 과제 종료</span><em>›</em></div>', '')
a = s.index("$('#set-end').onclick="); b = s.index('\n', a)
s = s[:a] + s[b + 1:]
a = s.index('.lg-ov{position:fixed'); b = s.index('\n', s.index('@media (max-width:560px){.ad-tbl .el'))
s = s[:a] + s[b + 1:]
for gone in ('lg-', 'lockstar_logs', 'script.google', 'set-end', '__lockstarLog'):
    assert gone not in s, gone
# (the original now declares <meta charset="utf-8"> itself inside <head>)
open(P, 'w', encoding='utf-8', newline='').write(s)
print('ok', len(s))
