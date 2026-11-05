// ページ共通処理
document.addEventListener('DOMContentLoaded',()=>{
  prepareFadeUpAnimation();
  createToc();
  initAnc();
  truncate(); // テキストの切り詰めはMTで制御する予定なので、実際は使わない?
  // setHeaderMargin();
  loadJson();
});

document.addEventListener('resize',()=>{
  initHeader();
});


// ヘッダー読み込み後のコールバック関数
function initHeader(){
  // * === ハンバーガーメニュー設定 ===
  $(function() {
    $('#btn01').click(function() {
        $(this).toggleClass('open');
        if ($(this).hasClass('open')) {
            $('#header-nav').addClass('open');
        } else {
            $('#header-nav').removeClass('open');
            // 展開されたサブメニューを全て閉じる
            resetSubmenu();
        }
        $('body').toggleClass('header-nav-open');
    });
  });

  // * === ヘッダーの高さ分だけコンテンツを下げる ===
  // $(window).on('load resize', function(){
  //   var height=$("#header").outerHeight();
  //   $("body").css("margin-top", height);
  // });

  setSubmenu();
  innerAnchor(document.querySelector('header'));
}

// フッター読み込み後のコールバック関数
function initFooter(){
  // * トップに戻る
  $(function() {
    var appear = false;
    var pagetop = $('.page-top');
    $(window).scroll(function () {
      if ($(this).scrollTop() > 400) {  //400pxスクロールしたら
        if (appear == false) {
          appear = true;
          pagetop.stop().animate({
            'right': '0px' //右から0pxの位置に
          }, 300); //0.3秒かけて現れる
        }
      } else {
        if (appear) {
          appear = false;
          pagetop.stop().animate({
            'right': '-70px' //右から-70pxの位置に
          }, 300); //0.3秒かけて隠れる
        }
      }
    });
  });
  innerAnchor(document.querySelector('footer'));
}

function innerAnchor(parent){
  parent.querySelectorAll('a[href*="#"]').forEach(elem=>{
    elem.addEventListener('click',(e)=>{
      const href = e.currentTarget.getAttribute('href');
      const host = location.protocol+'//'+location.host;
      const page_url = new URL(location.href);
      const anchor_url = new URL(href,host);
      if( anchor_url.pathname == page_url.pathname ){
        e.preventDefault();
        // ページ内移動
        var adjust = $('#header').outerHeight();
        // 移動先を調整 idの要素の位置をoffset()で取得して代入
        var top = (anchor_url.hash)? $(anchor_url.hash).offset().top : 0;
        var position = top - adjust;
        $('body,html').scrollTop(position);
      }
    });
  });
}



// サブメニュー展開
function setSubmenu(){
  document.querySelectorAll('.has-subcategory > a').forEach(elem=>{
    const icon = document.createElement('span');
    icon.className = 'icon';
    elem.appendChild(icon);
    elem.addEventListener('click',(e)=>{
      const parent = e.currentTarget.closest('.has-subcategory');
      parent.classList.toggle('active');
      const submenu = parent.querySelector('.header-nav-subcategory');
      if(!parent.classList.contains('active')){
        submenu.style.height = null;
      }else{
        submenu.style.height = submenu.scrollHeight + 'px';
      }
    });
  });
}

// h2タグFadeUpアニメーション準備
// .animation-scroll-fade-upクラスの要素の監視
// animationの実行は1度
function prepareFadeUpAnimation(){
  const targets = document.querySelectorAll('.animation-scroll-fade-up,.animation-scroll-in');
  // 出現位置はrootMarginで調整
  const options = {
    root: null,
    rootMargin:'0px 0px -10% 0px',
    threshold:0
  }
  // IntersectionObserver
  const iObserve = new IntersectionObserver(callbackIntersect, options);
  targets.forEach(elem=>{
    iObserve.observe(elem);
  });
  // .animatedを付与
  function callbackIntersect(entries, iObserve) {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        const elem = entry.target;
        if(!elem.classList.contains('animated')){
          elem.classList.add('animated');
        }
      }
    });
  }
}


// TOC自動作成
// h2/h3にidが設定されていたら目次として表示する
// タグが切り替わったらulを追加して階層を変える
function createToc(){
  const toc_elems = document.querySelectorAll('.toc-list');
  if( !toc_elems.length ){
    return;
  }
  let toc_list = [];
  let current_tag = '';
  document.querySelectorAll('h2[id],h3[id]').forEach(elem=>{
    if( elem.id == "" ){return;}
    let ct = elem.tagName.toLowerCase();
    if(current_tag == ''){
      current_tag = 'h2';
    }
    if(current_tag != ct && ct == 'h2'){
      toc_list.push('</ul>');
    }
    if(current_tag != ct && ct == 'h3'){
      toc_list.push('<ul>');
    }
    toc_list.push('<li><a href="#'+ elem.id +'">'+ elem.textContent +'</a></li>');
    current_tag = ct;
  });
  if( toc_list.length ){
    const toc_ul = document.createElement('ul');
    toc_ul.innerHTML = toc_list.join('');
    // 目次表示要素.tocが複数の場合にも対応する
    toc_elems.forEach(toc=>{
      toc.appendChild(toc_ul);
    });
  }
}

// Json読み込み
function loadJson(){
  const json_url = 'https://www.quest.co.jp/assets/data/pages.json';
  if(document.querySelector('[data-pageurl]')){
    fetch(json_url)
    .then((response) => {
      return response.json();
    })
    .then((data) => {
      setPageInfo(data);
    })
    .catch(
      (error) => {
        console.log(`Could not fetch verse: ${error}`);
      },
    );
  }
}

// 関連情報・関連ページ表示
function setPageInfo(json){
  document.querySelectorAll('[data-pageurl]').forEach(card=>{
    const url = card.dataset.pageurl;
    if(url){
      const item = searchJsonByUrl(json,url);
      // htmlを作る
      if(item){
        const content = [];
        // 表示内容が異なる
        if(card.dataset.related == 'info'){ // 関連情報・コラム
          content.push('<div class="card-box-image"><img src="'+item.image+'" alt="'+item.alt+'" width="100%" height="136"></div>');
          content.push('<div class="card-box-content"><div class="card-box-title">'+item.title+'</div>');
          content.push('<div class="card-box-text">'+trancText(item.text)+'</div></div>');
          if(item.tag != 'タグ無し'){
            content.push('<span class="card-tag '+getTagColor(item.tag)+'">'+item.tag+'</span>');
          }
        }else{ // 関連ページ
          content.push('<div class="card-box-image"><img src="'+item.image+'" alt="'+item.alt+'" width="100%" height="136"></div>');
          content.push('<div class="card-box-content"><div class="card-box-title">'+item.title+'</div>');
        }
        card.innerHTML = content.join('');
      }else{
        card.remove();
      }
    }
  });
}

function getTagColor(tag){
  const colors = {
    'tag-blue': ['PLM','ERP','CRM','ERP・CRM','ビジネスツール','データエンジニアリング','IT基盤','クラウド','セキュリティ','IT自動化','etc','Microsoft 365','設計・開発','設計・構築','運用・保守'],
    'tag-l-blue': ['半導体','エレクトロニクス','金融（保険・証券・銀行）','情報通信','エンタテインメント','公共・社会','移動（自動車・鉄道）','移動・物流','製造','ヘルスケア・メディカル'],
    'tag-yellow': ['コラム'],
    'tag-green': ['ホワイトペーパー'],
    'tag-pink': ['事例'],
  };
  let tagclass = '';
  Object.keys(colors).forEach((color)=>{
    if(colors[color].includes(tag)){
      tagclass = color;
      return;
    }
  });
  return tagclass;
}

// 続きを読むのテキスト生成
function trancText(text,count){
  const windowWidth = window.innerWidth;
  const breakPoint = 768;
  if( windowWidth < breakPoint ){
    count = 80;
  }else {
    count = 60;
  }
  return text.substring(0,count)+'…'+'<span class="link">続きを読む</span>';
}

// jsonデータのurlで検索してobjectを返す
function searchJsonByUrl(json,url){
  // #がついている場合、見つからなければとってから探す？
  // jsonのデータはindex.htmlを出力しない
  url = url.replace('index.html','');
  url = url.replace(/#(.+)$/,'');
  // 相対URLで比較するのでドメイン部分削除
  try{
    const uri = new URL(url);
    if(uri){
      url = uri.pathname;
    }
  }catch(e){}
  const fruitIndex = json.findIndex(data => data.url === url);
  return json[fruitIndex];
}

// ページ内リンクでヘッダが隠れるので調整
// function setHeaderMargin(){
//   const header_elem = document.getElementById('header');
//   if( header_elem ){
//     const rects = header_elem.getClientRects();
//     const header_height = rects[0].height;
//     document.querySelector('body').style.marginHeight = header_height+"px";
//     document.querySelectorAll('h2[id]:not(.adjusted),h3[id]:not(.adjusted)').forEach(elem=>{
//       // 直近にdivを入れて差し替える
//       const pre = document.createElement('div');
//       pre.id = elem.id;
//       elem.id = 'h-' + elem.id;
//       elem.parentElement.insertBefore(pre,elem);
//       pre.style.paddingTop = header_height+"px";
//       pre.style.marginTop = 0 - header_height+"px";
//       elem.classList.add('adjusted');
//     });
//   }
// }


// テキストを切り詰めて続きを読むを追加する
// 静的サイトの確認だけなので、固定文字数でいい

function truncate(){
  const windowWidth = window.innerWidth;
  const breakPoint = 768;
  const uri = new URL(window.location.href);
  var count = '';
  var moreRead = '';
  if(uri.pathname.startsWith('https://www.quest.co.jp/english/')){
    moreRead = 'more';
  }else {
    moreRead = '続きを読む';
  }
  if( windowWidth < breakPoint ){
    count = 80;
  }else {
    count = 60;
  }
  document.querySelectorAll('.text-truncate').forEach(elem=>{
    const base = elem.textContent;
    elem.innerHTML = base.substring(0,count)+'…'+'<span class="link">' + moreRead +'</span>';
  });

  const limit = document.querySelectorAll(".card-box-title");
  const len = 40;
  limit.forEach(str=>{
    str = str.textContent
    if (str.length > len) {
      str.substring(0, len) + "…";
    }
  });

}

const getElementMarginTop = (element) => {
  const styles = window.getComputedStyle(element);
  return parseFloat(styles.getPropertyValue(`margin-top`)) || 0;
};

const getElementPaddingTop = (element) => {
  const styles = window.getComputedStyle(element);
  return parseFloat(styles.getPropertyValue(`padding-top`)) || 0;
};


function resetSubmenu(){
  document.querySelectorAll('.has-subcategory').forEach(elem=>{
    elem.classList.remove('active');
    const submenu = elem.querySelector('.header-nav-subcategory');
    submenu.style.height = null;
  });
}

$(window).on('load', function() {
  let headerHeight = $('.l-header').outerHeight();
  let urlHash = location.hash;
  if (urlHash) {
    let position = $(urlHash).offset().top - headerHeight;
    $('body,html').scrollTop(position);
  }
});

function initAnc(){
$(function() {
  // #で始まるa要素をクリックした場合の処理
  $('a[href*="#"]').on('click',function() {
    // 移動先をずらすためにheaderの高さを取得
    var adjust = $('#header').outerHeight();
    // クリックしたページ内リンクの値を取得
    var href = $(this).attr("href");
    // 移動先を取得 リンク先(href）のidがある要素を探して代入
    var target = $(href == "#" || href == "" ? 'html' : href);
    // 移動先を調整 idの要素の位置をoffset()で取得して代入
    var position = target.offset().top - adjust;
    $('body,html').scrollTop(position);
    return false;
  });
});
}
