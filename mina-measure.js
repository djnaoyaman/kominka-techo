'use strict';
(() => {
  // Shared tag IDs are set only after both are verified in the MINA account.
  const GTM_ID = 'GTM-5C8NB8QH';
  const GA4_ID = 'G-H8FLV1B8H1';
  const origin = 'https://djnaoyaman.github.io';
  const sites = new Map([["/kominka-techo/cases/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"再生事例｜古民家再生手帖","content_group":"cases","content_id":"cases"}],["/kominka-techo/desk/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"現場手帖｜古民家再生手帖","content_group":"desk","content_id":"desk"}],["/kominka-techo/editors/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"編集会議と方針｜古民家再生手帖","content_group":"editors","content_id":"editors"}],["/kominka-techo/guide/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"はじめての古民家再生｜古民家再生手帖","content_group":"guide","content_id":"guide"}],["/kominka-techo/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"古民家再生手帖｜古民家再生とリノベーションの専門誌","content_group":"home","content_id":"home"}],["/kominka-techo/library/all/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"記事一覧｜古民家再生手帖","content_group":"library-all","content_id":"library-all"}],["/kominka-techo/library/diy/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"DIY・修繕｜古民家再生手帖","content_group":"library-diy","content_id":"library-diy"}],["/kominka-techo/library/local/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"日本の再生事例｜古民家再生手帖","content_group":"library-local","content_id":"library-local"}],["/kominka-techo/library/start/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"再生の基本｜古民家再生手帖","content_group":"library-start","content_id":"library-start"}],["/kominka-techo/library/structure/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"構造・素材｜古民家再生手帖","content_group":"library-structure","content_id":"library-structure"}],["/kominka-techo/library/use/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"古民家の利活用｜古民家再生手帖","content_group":"library-use","content_id":"library-use"}],["/kominka-techo/library/window/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"建具・断熱｜古民家再生手帖","content_group":"library-window","content_id":"library-window"}],["/kominka-techo/library/world/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"世界の再生事例｜古民家再生手帖","content_group":"library-world","content_id":"library-world"}],["/kominka-techo/read/asbestos-before-diy/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"天井板を一枚はがす前に、石綿の有無を調べる｜古民家再生手帖","content_group":"plan","content_id":"asbestos-before-diy"}],["/kominka-techo/read/aveleda-wine/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"ワインを味わい、家族の歴史に出会う納屋の店｜古民家再生手帖","content_group":"world","content_id":"aveleda-wine"}],["/kominka-techo/read/bare-wood-brush/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"無塗装の木棚のほこりを、柔らかな刷毛で払う｜古民家再生手帖","content_group":"diy","content_id":"bare-wood-brush"}],["/kominka-techo/read/bolberg-office/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"黒い板壁に光を通し、干し草の納屋を仕事場に｜古民家再生手帖","content_group":"world","content_id":"bolberg-office"}],["/kominka-techo/read/brass-pulls/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"真鍮の引き手を磨く前に、古色を残す手入れ｜古民家再生手帖","content_group":"diy","content_id":"brass-pulls"}],["/kominka-techo/read/bukchon-center/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"町を訪ねる人と、ご近所さんが居合わせる韓屋｜古民家再生手帖","content_group":"world","content_id":"bukchon-center"}],["/kominka-techo/read/cafe-kitchen-plan/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"古民家カフェの厨房は、昼の献立から設計する｜古民家再生手帖","content_group":"use","content_id":"cafe-kitchen-plan"}],["/kominka-techo/read/clay-trowel/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"土壁の左官入門、見本板でこてを入れる頃合いを知る｜古民家再生手帖","content_group":"diy","content_id":"clay-trowel"}],["/kominka-techo/read/cloth-draught-roll/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"余り布で縫う、木の窓辺に置くすきま風よけ｜古民家再生手帖","content_group":"diy","content_id":"cloth-draught-roll"}],["/kominka-techo/read/curtain-hem/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"窓辺の冷えを和らげる、カーテンの裾の直し方｜古民家再生手帖","content_group":"diy","content_id":"curtain-hem"}],["/kominka-techo/read/door-hinge-check/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"木の開き戸が枠にこすれるときの丁番の点検｜古民家再生手帖","content_group":"diy","content_id":"door-hinge-check"}],["/kominka-techo/read/durslade-farm/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"かつての牛舎と豚舎をつなぐ、農場のギャラリー｜古民家再生手帖","content_group":"world","content_id":"durslade-farm"}],["/kominka-techo/read/ebetsu-dairy/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"春まで休む牛舎と、冬も人が訪ねる農場の母屋｜古民家再生手帖","content_group":"local","content_id":"ebetsu-dairy"}],["/kominka-techo/read/fire-safety-for-guests/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"母屋に家主、離れに宿泊客。民泊の消防相談の進め方｜古民家再生手帖","content_group":"use","content_id":"fire-safety-for-guests"}],["/kominka-techo/read/first-survey/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"古民家再生、はじめの一歩。最初の下見で見るところ｜古民家再生手帖","content_group":"plan","content_id":"first-survey"}],["/kominka-techo/read/floorboard-care/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"古い板の間の黒ずみ、削る前に試したい手入れ｜古民家再生手帖","content_group":"diy","content_id":"floorboard-care"}],["/kominka-techo/read/fusuma-backing/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"ふすまの小さな破れに、糸を通した厚紙を当てる｜古民家再生手帖","content_group":"diy","content_id":"fusuma-backing"}],["/kominka-techo/read/hirao-circle/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"夕飯までの九十分、庭と畳の部屋で過ごす子ども食堂｜古民家再生手帖","content_group":"local","content_id":"hirao-circle"}],["/kominka-techo/read/hizume-hirai/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"紫波の商家に残る味。おむすび百個を握った夜｜古民家再生手帖","content_group":"local","content_id":"hizume-hirai"}],["/kominka-techo/read/hobart-barn/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"六十二平方メートルの馬小屋で天井の高さを味わう｜古民家再生手帖","content_group":"world","content_id":"hobart-barn"}],["/kominka-techo/read/hoian-gallery/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"古いれんが壁の足元に、作品を支える線が走る｜古民家再生手帖","content_group":"world","content_id":"hoian-gallery"}],["/kominka-techo/read/itaipava-stable/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"古い馬小屋の区画を読み直し、台所と寝室を置く｜古民家再生手帖","content_group":"world","content_id":"itaipava-stable"}],["/kominka-techo/read/ixiim-rope/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"農園の機械室を食堂に。客席に下がるロープの役目｜古民家再生手帖","content_group":"world","content_id":"ixiim-rope"}],["/kominka-techo/read/iya-ochiai/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"山の斜面に八棟。祖谷の茅葺き宿が教える道案内｜古民家再生手帖","content_group":"local","content_id":"iya-ochiai"}],["/kominka-techo/read/kakishibu-sample/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"古い柱に合う棚板の色を、柿渋と端材で探す｜古民家再生手帖","content_group":"diy","content_id":"kakishibu-sample"}],["/kominka-techo/read/karoo-lodge/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"風をよけ、陽を招く。農家の玄関にできた中庭｜古民家再生手帖","content_group":"world","content_id":"karoo-lodge"}],["/kominka-techo/read/kuki-bookshop/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"風呂のない家に、本が集まる。漁村の坂の上の店｜古民家再生手帖","content_group":"local","content_id":"kuki-bookshop"}],["/kominka-techo/read/legnano-floor/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"イタリアの二軒に学ぶ、外して使う床、残す石壁｜古民家再生手帖","content_group":"world","content_id":"legnano-floor"}],["/kominka-techo/read/limewash-swatch/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"石灰塗料の色見本をつくり、障子越しの光で選ぶ｜古民家再生手帖","content_group":"diy","content_id":"limewash-swatch"}],["/kominka-techo/read/madhav-bagh/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"四室の宿に、町の記憶を案内する廊下をつくる｜古民家再生手帖","content_group":"world","content_id":"madhav-bagh"}],["/kominka-techo/read/major-renovation-permit/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"古民家の改修に建築確認が必要になるのはいつか｜古民家再生手帖","content_group":"plan","content_id":"major-renovation-permit"}],["/kominka-techo/read/marrakech-skate/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"中庭を囲む四室の宿が、町のスケート教室を支える｜古民家再生手帖","content_group":"world","content_id":"marrakech-skate"}],["/kominka-techo/read/minpaku-or-inn/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"古民家を一棟貸しの宿にする。民泊と旅館業の選び方｜古民家再生手帖","content_group":"use","content_id":"minpaku-or-inn"}],["/kominka-techo/read/moisture-log/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"結露か雨漏りか、窓と壁の湿りを見分ける記録法｜古民家再生手帖","content_group":"plan","content_id":"moisture-log"}],["/kominka-techo/read/music-barn/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"古い納屋で録音する人と、隣で眠る人のために｜古民家再生手帖","content_group":"world","content_id":"music-barn"}],["/kominka-techo/read/nishijin-clay/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"冬は畳、春から土間へ。織屋の町家で土をこねる｜古民家再生手帖","content_group":"local","content_id":"nishijin-clay"}],["/kominka-techo/read/old-house-electricity/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"コンセントを増やす前に、朝と夜の台所を描く｜古民家再生手帖","content_group":"plan","content_id":"old-house-electricity"}],["/kominka-techo/read/open-day/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"月に一度、古民家をひらく。最初の体験会の設計図｜古民家再生手帖","content_group":"use","content_id":"open-day"}],["/kominka-techo/read/payangan-indigo/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"ジャワの古材をバリに運び、住まいの隣に藍染め工房｜古民家再生手帖","content_group":"world","content_id":"payangan-indigo"}],["/kominka-techo/read/pelissanne-tree/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"大きな木を囲む読書室。枝と同じ高さで本を開く｜古民家再生手帖","content_group":"world","content_id":"pelissanne-tree"}],["/kominka-techo/read/plaster-masking/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"漆喰と柱の境目をまっすぐに。端材で養生を練習する｜古民家再生手帖","content_group":"diy","content_id":"plaster-masking"}],["/kominka-techo/read/rainwater-route/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"雨どいの詰まりを疑ったら、地上から水の道を追う｜古民家再生手帖","content_group":"plan","content_id":"rainwater-route"}],["/kominka-techo/read/room-map/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"写真が百枚あっても迷わない、部屋の見取り図の描き方｜古民家再生手帖","content_group":"diy","content_id":"room-map"}],["/kominka-techo/read/sa-taronja/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"養鶏場の片隅で、築三百年を超す石の家が宿に｜古民家再生手帖","content_group":"world","content_id":"sa-taronja"}],["/kominka-techo/read/salvage/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"外す前に行き先を決める。古建具と古材の譲り方｜古民家再生手帖","content_group":"diy","content_id":"salvage"}],["/kominka-techo/read/seasons/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"雨、落ち葉、雪。古民家の一年を手入れの暦にする｜古民家再生手帖","content_group":"plan","content_id":"seasons"}],["/kominka-techo/read/shikii-strip/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"障子がつかえる木の敷居、すべりテープを貼り替える｜古民家再生手帖","content_group":"diy","content_id":"shikii-strip"}],["/kominka-techo/read/shiwa-magai/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"紫波から来た曲屋。土間と囲炉裏が出会うところ｜古民家再生手帖","content_group":"use","content_id":"shiwa-magai"}],["/kominka-techo/read/shiwa-reuse-grants/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"古民家の補助金、住む場合と人を招く場合の違い｜古民家再生手帖","content_group":"plan","content_id":"shiwa-reuse-grants"}],["/kominka-techo/read/shiwa-winter/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"冬の紫波、空き家の鍵を閉める前に。水抜きの引き継ぎ｜古民家再生手帖","content_group":"plan","content_id":"shiwa-winter"}],["/kominka-techo/read/shoji-roll/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"障子紙を一枚で張り替える、曲がりを防ぐ仮留め｜古民家再生手帖","content_group":"diy","content_id":"shoji-roll"}],["/kominka-techo/read/shoji-square/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"破れた障子紙を一マスだけ、桟に沿って張り替える｜古民家再生手帖","content_group":"diy","content_id":"shoji-square"}],["/kominka-techo/read/sliding-track/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"戸車付き引き戸の重さを、下レールの掃除で確かめる｜古民家再生手帖","content_group":"diy","content_id":"sliding-track"}],["/kominka-techo/read/slotfelt-barn/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"舟を伏せたような納屋に、動かせる三つの箱を置く｜古民家再生手帖","content_group":"world","content_id":"slotfelt-barn"}],["/kominka-techo/read/small-building-new-use/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"小さな古民家を店に変える。200㎡の意味を知る｜古民家再生手帖","content_group":"use","content_id":"small-building-new-use"}],["/kominka-techo/read/strehla-hall/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"納屋に三つの専用室が入らない。町が選んだ兼用の広間｜古民家再生手帖","content_group":"world","content_id":"strehla-hall"}],["/kominka-techo/read/tatami-grain/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"い草の畳を一畳ずつ、織り目に沿って掃除する｜古民家再生手帖","content_group":"diy","content_id":"tatami-grain"}],["/kominka-techo/read/timber-seismic-survey/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"続き間の障子を残したい。耐震診断で何を伝えるか｜古民家再生手帖","content_group":"plan","content_id":"timber-seismic-survey"}],["/kominka-techo/read/two-renovation-estimates/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"古民家改修の見積書、二社の金額が違う理由を探す｜古民家再生手帖","content_group":"plan","content_id":"two-renovation-estimates"}],["/kominka-techo/read/ueno-sakuragi/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"昭和の三軒家をつなぐ路地と、みんなの貸し座敷｜古民家再生手帖","content_group":"local","content_id":"ueno-sakuragi"}],["/kominka-techo/read/wall-layers/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"土壁の中にあるもの。竹小舞、すさ、荒壁を知る｜古民家再生手帖","content_group":"diy","content_id":"wall-layers"}],["/kominka-techo/read/window-seal/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"木製窓のすきま風を紙片で探し、すきま材を選ぶ｜古民家再生手帖","content_group":"diy","content_id":"window-seal"}],["/kominka-techo/read/winter-zone/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"冬の家を小さく使う。部分断熱の範囲を決める｜古民家再生手帖","content_group":"plan","content_id":"winter-zone"}],["/kominka-techo/read/workshop-math/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"六人の教室は続けられるか。古民家の月の収支を読む｜古民家再生手帖","content_group":"use","content_id":"workshop-math"}],["/kominka-techo/read/xiadi-bookstore/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"田んぼの中の書店は、三方の土壁に光を落とす｜古民家再生手帖","content_group":"world","content_id":"xiadi-bookstore"}],["/kominka-techo/read/yufuin-konjak/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"同じ庄屋の家に、八畳の和室と十二畳の洋室がある｜古民家再生手帖","content_group":"local","content_id":"yufuin-konjak"}],["/kominka-techo/sources/",{"site_id":"kominka_techo","site_category":"lifestyle","page_title":"資料室｜古民家再生手帖","content_group":"sources","content_id":"sources"}]]);
  const path = location.pathname.replace(/\/index\.html$/, '/');
  const site = sites.get(path);
  if (!site || document.querySelector('link[rel=canonical]')?.href !== origin + path || location.origin !== origin || window.top !== window.self || window.minaMeasureReady) return;
  const panel = document.getElementById('mina-privacy');
  const consent = document.getElementById('mina-consent');
  const status = document.getElementById('mina-consent-status');
  if (!panel || !consent || !status) return;
  window.minaMeasureReady = true;
  const key = 'mina:consent:' + site.site_id + ':v1';
  const productionKey = 'mina:production';
  const optOutKey = 'mina:opt-out';
  const disableKey = 'ga-disable-' + GA4_ID;
  const page = {...site, page_location: origin + path, page_referrer: ''};
  const configured = /^GTM-[A-Z0-9]+$/.test(GTM_ID) && /^G-[A-Z0-9]+$/.test(GA4_ID);
  const params = new URLSearchParams(location.search);
  const optOut = params.get('mina_no_track') === '1';
  const preview = [...params.keys()].some(k => /^(?:(?:qa|debug|test|preview|release)(?:$|[_-])|gtm_)/i.test(k)) ||
    params.get('via') === 'test' || /^#(?:preview|debug|qa|test|gtm_)/i.test(location.hash);
  const on = value => value === '1' || value === 'true';
  let ready = false, counted = false, loaded = false, stopped = false, failed = false;

  // Read the current decision before each activity, including restored/cross-tab pages.
  function choice() {
    try {
      if (optOut) {
        localStorage.setItem(productionKey, '1');
        localStorage.setItem(key, 'denied');
      }
      if (!configured || optOut || preview || location.origin !== origin ||
          location.pathname.replace(/\/index\.html$/, '/') !== path ||
          navigator.webdriver || navigator.globalPrivacyControl || navigator.doNotTrack === '1' ||
          window.doNotTrack === '1' || window.minaOptOut || location.search ||
          document.visibilityState === 'prerender' ||
          on(localStorage.getItem(productionKey)) || on(localStorage.getItem(optOutKey)) ||
          Object.keys(window).some(k => k.startsWith('ga-disable-') && window[k] && !(stopped && k === disableKey)))
        return 'blocked';
      return localStorage.getItem(key) === 'granted' ? 'granted' : 'denied';
    } catch { return 'blocked'; }
  }

  // MINA Official is initialized by the shared GTM container on gtm.js.
  // Queue Google tag commands for that destination only. No other loader or config.
  function cmd() { window.dataLayer.push(arguments); }

  function load() {
    if (loaded) return;
    const layer = window.dataLayer = window.dataLayer || [];
    // No consent-mode pings before opt-in. Never enable ads or automatic page views.
    cmd('consent', 'default', {
      analytics_storage:'granted', ad_storage:'denied', ad_user_data:'denied',
      ad_personalization:'denied', personalization_storage:'denied'
    });
    cmd('set', {
      ...page, send_page_view:false, allow_google_signals:false,
      allow_ad_personalization_signals:false, ads_data_redaction:true, url_passthrough:false
    });
    layer.push({...page, 'gtm.start':Date.now(), event:'gtm.js'});
    const tag = document.createElement('script');
    tag.async = true;
    tag.referrerPolicy = 'no-referrer';
    tag.src = 'https://www.googletagmanager.com/gtm.js?id=' + GTM_ID;
    tag.onerror = () => { failed = true; refresh(); };
    loaded = true;
    document.head.appendChild(tag);
  }

  function stop() {
    if (!loaded || stopped) return;
    window[disableKey] = true;
    stopped = true;
  }

  // Reconstruct each event so no arbitrary field, user input or stale value survives.
  function publish(event, extra = {}) {
    if (!ready || failed || stopped || document.prerendering || choice() !== 'granted') return;
    try {
      load();
      cmd('event', event, {...page, ...extra, send_to:GA4_ID});
      if (event === 'page_view') counted = true;
    } catch { failed = true; stop(); }
  }

  function refresh() {
    const state = choice();
    consent.disabled = state === 'blocked';
    consent.checked = state === 'granted';
    panel.hidden = !configured;
    if (!consent.checked) stop();
    else if (!counted) publish('page_view');
    status.textContent = consent.disabled ? 'この環境では計測しません。' :
      !consent.checked ? 'オフ' : failed ? '計測を読み込めませんでした。' :
      stopped ? '次に開いたときからオンになります。' : 'オン　チェックを外すと停止します。';
  }
  consent.addEventListener('change', () => {
    if (choice() === 'blocked') return refresh();
    try { localStorage.setItem(key, consent.checked ? 'granted' : 'denied'); }
    catch {
      stop();
      consent.checked = false;
      consent.disabled = true;
      status.textContent = '設定を保存できないため、計測を停止しました。';
      return;
    }
    refresh();
  });
  window.addEventListener('storage', refresh);
  window.addEventListener('pageshow', refresh);
  document.addEventListener('prerenderingchange', refresh);
  document.addEventListener('mina:activity', ({detail:d}) => {
    if (!d || d.site_id !== site.site_id) return;
    if (d.event === 'page_view') {
      ready = true;
      refresh();
    } else if (!counted || choice() !== 'granted') {
      if (loaded) stop();
    } else if (['content_end','search'].includes(d.event)) {
      publish(d.event);
    } else if (d.event === 'share' && ['native','copy_link'].includes(d.method)) {
      publish('share', {method:d.method});
    }
  });
  ready=true;
  refresh();
})();

