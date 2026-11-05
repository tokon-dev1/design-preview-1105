// htmlファイルをinclude風
// <div data-include="https://www.quest.co.jp/header.html"></div>
// 読み込んだファイルからのパスになるので、URL絶対指定の方が良い
// divと差し替え（divは残らない）

document.addEventListener('DOMContentLoaded',()=>{
  document.querySelectorAll('[data-include]').forEach(elem=>{
    // ファイルを取得して吐き出すだけ
    const file = elem.dataset.include;
    const target = elem;
    const target_parent = elem.parentNode;
    let callback = elem.dataset.func;
    fetch(file)
    .then((response) => {
      return response.text();
    }).then((text) => {
      // body内だけでいい（headとかはカットしたいのでDOMに変換する）
      // 必要なところしかないファイルはそのまま入れればいい
      const include_dom = text2dom(text);
      const include_body = include_dom.querySelector('body');
      const insert_nodes = [];
      if( include_body ){
        Array.from(include_body.childNodes).forEach(node=>{
          insert_nodes.push(target_parent.insertBefore(node,target));
        });
      }
      // htmlインクルード後にやることがあればここでやる(呼び出し元htmlのDOMContentLoadedには間に合わないので)
      // data-callbackがあればそれも呼び出す
      // アニメーション設定
      insert_nodes.forEach(new_node=>{
        if (new_node instanceof Element) { // Elementだけを対象にする
          prepareFadeUpAnimation(new_node);
        }
      });
      // callback
      if(callback && typeof callback !== 'undefined'){
        eval(`${callback}()`);
      }
      // include用のタグを削除
      target.remove();
    }).catch(
      (error) => {
        target.textContent = `Could not fetch verse: ${error}`
      },
    );
  });
});

function text2dom(textHtml) {
    const parser = new DOMParser();
    const $document = parser.parseFromString(textHtml, 'text/html');
    return $document;
}