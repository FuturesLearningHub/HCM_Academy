/* House look for the older scenes (load after engine.js, before the scene script): every dark C.card becomes a black
   card with the big gold V; every cream C.card becomes a gold card. Timing and narration are unchanged. */
(function(){
  var card = C.card;
  C.card = function(o){
    var h = card(o);
    if (o.theme === 'cream') return h.replace('class="card pc"', 'class="card gold"');
    return h.replace('class="card"', 'class="card blk"')
            .replace('<img class="vmark"', '<img class="vbig" src="' + VIDEO.root + 'assets/img/vu-v-icon.png" alt="" /><img class="vmark"');
  };
  document.head.insertAdjacentHTML('beforeend', '<link rel="stylesheet" href="engine/house.css" />');
})();
