(() => {
  const links=document.querySelectorAll('[data-tools-link],[data-schedule-link]');
  if(!links.length)return;
  if(['/', '/index.html'].includes(location.pathname)) {
    for(const a of links)a.href='#tools-return-help';
    try {
      const url=new URL(new URLSearchParams(location.search).get('return'));
      if(!['http:','https:'].includes(url.protocol)||url.username||url.password||!url.pathname.endsWith('/teacher/tools/index.html'))throw Error();
      document.querySelector('[data-tools-link]').href=url.href;
      document.querySelector('[data-schedule-link]').href=new URL('../schedule-teacher.html',url).href;
    } catch(_) {}
  } else {
    document.getElementById('tools-return-help').hidden=true;
    for(const a of document.querySelectorAll('a[href^="http://127.0.0.1:"]')) {
      const url=new URL(a.href);url.searchParams.set('return',new URL('../index.html',location.href).href);a.href=url.href;
    }
  }
})();
