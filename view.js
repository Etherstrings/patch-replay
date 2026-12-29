function view(){
 const r=result;
 $('stage').innerHTML=cards('<video controls playsinline preload="auto" aria-label="Zero and missing · 25 seconds" src="./zero.mp4#t=1.5"></video>'+note(t('25 秒英文无声短片 · 画面为独立示意。','25-second silent walkthrough · original illustrations.'))+
 '<a href="./zero.mp4" download>MP4 ↓</a>　<a href="https://github.com/StaysUp/agentbus-cockpit/pull/121">AgentBus #121 ↗</a>　<a href="https://github.com/Obyflow/obyflow/pull/253">Obyflow #253 ↗</a>',
 t('数值判定','Numeric check'),r.after.count??t('无计数','No count'),t('零是一次有效测量。没有测量时才能使用备用值。第二个 PR 增加的是回归测试。','A measured zero is valid. The second PR contributes tests for this distinction.'),[[t('旧显示','Old display'),r.before.count],[t('旧耗时','Illustrative old ms'),r.before.ms],[t('正确耗时','Expected ms'),r.after.ms]])+
 '<section class="card extra">'+title(t('对照判断','Decision rules'))+'<pre>count ? show(count) : blank  →  count == null ? blank : show(count)\nmeasured || fallback         →  measured ?? fallback</pre></section>';
}
