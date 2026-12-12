<script>
(function(){
  var q=new URLSearchParams(location.search),zakat=q.get('fund')==='zakat',monthly=q.get('monthly')==='1';
  function $(id){return document.getElementById(id)}
  if(zakat){
    $('ty-title').textContent=monthly?'Thank you for your monthly Zakat.':'Thank you for your Zakat.';
    $('ty-lead').innerHTML='JazakAllahu khairan. Your Zakat has been received and will be kept in a separate Zakat fund, used only for Zakat-eligible purposes. A receipt is on its way to your email. Please keep it for your tax records.';
    $('ty-ur-title').textContent='آپ کی زکوٰۃ کا شکریہ';
    $('ty-ur-lead').textContent='جزاک اللہ خیراً۔ آپ کی زکوٰۃ موصول ہو گئی ہے اور الگ زکوٰۃ فنڈ میں رکھی جائے گی، جو صرف زکوٰۃ کے شرعی مصارف پر خرچ ہوگی۔ رسید آپ کی ای میل پر بھیج دی گئی ہے؛ براہِ کرم اسے ٹیکس ریکارڈ کے لیے محفوظ رکھیں۔';
  } else if(monthly){
    $('ty-title').textContent='Thank you for giving monthly.';
  }
  if(monthly){$('ty-monthly').hidden=false;$('ty-ur-monthly').hidden=false}
  var url='https://rahmatwelfare.org/',msg='I just supported Rahmat Medical Center & Hospital, a charitable hospital being built in Faisalabad, Pakistan. Join me: ';
  $('sh-wa').href='https://wa.me/?text='+encodeURIComponent(msg+url);
  $('sh-fb').href='https://www.facebook.com/sharer/sharer.php?u='+encodeURIComponent(url);
  $('sh-copy').addEventListener('click',function(){
    var b=this;function done(){b.textContent='Link copied';setTimeout(function(){b.textContent='Copy link'},2000)}
    if(navigator.clipboard){navigator.clipboard.writeText(url).then(done,function(){prompt('Copy this link:',url)})}else{prompt('Copy this link:',url)}
  });
})();
</script>
<style>.ty-mark{width:72px;height:66px;margin:0 auto 20px;display:block;background:var(--leaf);-webkit-mask:url(/assets/leaf-mark.svg) center/contain no-repeat;mask:url(/assets/leaf-mark.svg) center/contain no-repeat}</style>
