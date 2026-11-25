# -*- coding: utf-8 -*-
import sys, json, urllib.parse, urllib.request, xml.etree.ElementTree as ET
import xbmcgui, xbmcplugin, xbmc

BASE = sys.argv[0]
HANDLE = int(sys.argv[1])
PARAMS = dict(urllib.parse.parse_qsl(sys.argv[2].lstrip('?')))
LANG = PARAMS.get('lang', 'es')

NEWS = [
 ('Debian', 'https://www.debian.org/News/news'),
 ('GNOME', 'https://www.gnome.org/feed/'),
 ('KDE', 'https://dot.kde.org/rss.xml'),
 ('Mozilla', 'https://blog.mozilla.org/en/feed/'),
 ('LibreOffice', 'https://blog.documentfoundation.org/feed/'),
 ('Linux Mint', 'https://blog.linuxmint.com/?feed=rss2'),
 ('Blender', 'https://www.blender.org/feed/'),
]
SOFTWARE = [
 ('LibreOffice', 'Microsoft Office', 'https://www.libreoffice.org/'),
 ('GIMP', 'Adobe Photoshop', 'https://www.gimp.org/'),
 ('Inkscape', 'Adobe Illustrator', 'https://inkscape.org/'),
 ('Kdenlive', 'Adobe Premiere Pro', 'https://kdenlive.org/'),
 ('FreeCAD', 'AutoCAD', 'https://www.freecad.org/'),
 ('Jitsi Meet', 'Microsoft Teams', 'https://jitsi.org/'),
 ('7-Zip', 'WinRAR', 'https://www.7-zip.org/'),
 ('Audacity', 'Adobe Audition', 'https://www.audacityteam.org/'),
 ('VLC', 'Commercial media players', 'https://www.videolan.org/vlc/'),
 ('Blender', '3ds Max', 'https://www.blender.org/'),
]
VIDEOS = [
 ('Blender', 'https://www.youtube.com/@BlenderOfficial/videos'),
 ('KDE', 'https://www.youtube.com/@kdecommunity/videos'),
 ('The Linux Foundation', 'https://www.youtube.com/@LinuxfoundationOrg/videos'),
 ('LibreOffice', 'https://www.youtube.com/@LibreOffice/videos'),
]

DISTROS = [
 ('Debian','https://www.debian.org/'),('Ubuntu','https://ubuntu.com/'),('Linux Mint','https://linuxmint.com/'),('Fedora','https://fedoraproject.org/'),('Arch Linux','https://archlinux.org/'),('openSUSE','https://www.opensuse.org/'),('Manjaro','https://manjaro.org/'),('EndeavourOS','https://endeavouros.com/'),('MX Linux','https://mxlinux.org/'),('Zorin OS','https://zorin.com/os/'),('elementary OS','https://elementary.io/'),('Pop!_OS','https://system76.com/pop/'),('Kali Linux','https://www.kali.org/'),('Parrot OS','https://parrotsec.org/'),('Alpine Linux','https://alpinelinux.org/'),('Gentoo','https://www.gentoo.org/'),('NixOS','https://nixos.org/'),('Slackware','https://www.slackware.com/'),('Puppy Linux','https://puppylinux-woof-ce.github.io/'),('Tails','https://tails.net/')]
COMMUNITIES = {
 'world': [('NYLUG — USA','https://www.nylug.org/'),('SVLUG — USA','https://www.svlug.org/'),('BALUG — USA','https://www.balug.org/'),('Linux Australia','https://www.linux.org.au/'),('Hispalinux — España','https://www.hispalinux.es/'),('Sydney Linux User Group','https://www.slug.org.au/'),('Linux Users of Victoria','https://www.luv.asn.au/')],
 'latam': [('CaFeLUG — Argentina','https://www.cafelug.org.ar/'),('USLA — Argentina','https://www.usla.org.ar/'),('Viva o Linux — Brasil','https://www.vivaolinux.com.br/'),('Software Livre Brasil','https://softwarelivre.org/'),('GNUChile — Chile','https://www.gnuchile.cl/'),('Ubuntu Colombia','https://ubuntu-co.com/'),('GULEV — México','https://www.gulev.org.mx/'),('APESOL — Perú','https://www.apesol.org/'),('FLISoL — América Latina','https://flisol.info/')],
 'pending': [('GRULIC — Argentina',None),('LUGNA — Argentina',None),('Tchelinux — Brasil',None),('GULIX — Chile',None),('BogoArch — Colombia',None),('GLUD — Colombia',None),('VELUG — Venezuela',None),('TALUG — Venezuela',None),('GUTL — Cuba',None),('GUL-NIC — Nicaragua',None),('GULCR — Costa Rica',None),('Ubuntu Uruguay',None)]
}
DIRECTORIES = [('Free Software Directory','https://directory.fsf.org/'),('AlternativeTo','https://alternativeto.net/'),('Flathub','https://flathub.org/'),('KDE Applications','https://apps.kde.org/'),('GNOME Apps','https://apps.gnome.org/')]
CONFERENCES = [('FOSDEM','https://fosdem.org/'),('DebConf','https://debconf.org/'),('Chaos Computer Club','https://media.ccc.de/'),('Linux Foundation','https://www.linuxfoundation.org/')]

def show_links(items):
    for name, url in items:
        if url: add(name, 'open', False, url=url, lang=LANG)
        else: add(name + label(' [Por verificar]', ' [To verify]'), 'pending', False, lang=LANG)

DISTROS = [
 ('Debian','https://www.debian.org/'),('Ubuntu','https://ubuntu.com/'),('Linux Mint','https://linuxmint.com/'),('Fedora','https://fedoraproject.org/'),('Arch Linux','https://archlinux.org/'),('openSUSE','https://www.opensuse.org/'),('Manjaro','https://manjaro.org/'),('EndeavourOS','https://endeavouros.com/'),('MX Linux','https://mxlinux.org/'),('Zorin OS','https://zorin.com/os/'),('elementary OS','https://elementary.io/'),('Pop!_OS','https://system76.com/pop/'),('Kali Linux','https://www.kali.org/'),('Parrot OS','https://parrotsec.org/'),('Alpine Linux','https://alpinelinux.org/'),('Gentoo','https://www.gentoo.org/'),('NixOS','https://nixos.org/'),('Slackware','https://www.slackware.com/'),('Puppy Linux','https://puppylinux-woof-ce.github.io/'),('Tails','https://tails.net/')]
COMMUNITIES = {
 'world': [('NYLUG — USA','https://www.nylug.org/'),('SVLUG — USA','https://www.svlug.org/'),('BALUG — USA','https://www.balug.org/'),('Linux Australia','https://www.linux.org.au/'),('Hispalinux — España','https://www.hispalinux.es/'),('Sydney Linux User Group','https://www.slug.org.au/'),('Linux Users of Victoria','https://www.luv.asn.au/')],
 'latam': [('CaFeLUG — Argentina','https://www.cafelug.org.ar/'),('USLA — Argentina','https://www.usla.org.ar/'),('Viva o Linux — Brasil','https://www.vivaolinux.com.br/'),('Software Livre Brasil','https://softwarelivre.org/'),('GNUChile — Chile','https://www.gnuchile.cl/'),('Ubuntu Colombia','https://ubuntu-co.com/'),('GULEV — México','https://www.gulev.org.mx/'),('APESOL — Perú','https://www.apesol.org/'),('FLISoL — América Latina','https://flisol.info/')],
 'pending': [('GRULIC — Argentina',None),('LUGNA — Argentina',None),('Tchelinux — Brasil',None),('GULIX — Chile',None),('BogoArch — Colombia',None),('GLUD — Colombia',None),('VELUG — Venezuela',None),('TALUG — Venezuela',None),('GUTL — Cuba',None),('GUL-NIC — Nicaragua',None),('GULCR — Costa Rica',None),('Ubuntu Uruguay',None)]
}
DIRECTORIES = [('Free Software Directory','https://directory.fsf.org/'),('AlternativeTo','https://alternativeto.net/'),('Flathub','https://flathub.org/'),('KDE Applications','https://apps.kde.org/'),('GNOME Apps','https://apps.gnome.org/')]
CONFERENCES = [('FOSDEM','https://fosdem.org/'),('DebConf','https://debconf.org/'),('Chaos Computer Club','https://media.ccc.de/'),('Linux Foundation','https://www.linuxfoundation.org/')]

def show_links(items):
    for name, url in items:
        if url: add(name, 'open', False, url=url, lang=LANG)
        else: add(name + label(' [Por verificar]', ' [To verify]'), 'pending', False, lang=LANG)

def label(es, en): return es if LANG == 'es' else en

def add(title, mode=None, folder=True, **kwargs):
    args = {'mode': mode} if mode else {}
    args.update(kwargs)
    url = BASE + '?' + urllib.parse.urlencode(args)
    item = xbmcgui.ListItem(label=title)
    item.setInfo('video', {'title': title})
    xbmcplugin.addDirectoryItem(HANDLE, url, item, isFolder=folder)

def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent':'Kodi OpenSourceHub/0.3 (+https://kodi.tv)'})
    with urllib.request.urlopen(req, timeout=12) as response:
        return response.read(1024 * 1024)

def rss_items(url):
    root = ET.fromstring(fetch(url))
    items = root.findall('.//item')
    if items:
        for entry in items[:30]:
            yield (entry.findtext('title') or 'News', entry.findtext('link') or '')
    else:
        ns = {'a':'http://www.w3.org/2005/Atom'}
        for entry in root.findall('.//a:entry', ns)[:30]:
            link = entry.find('a:link', ns)
            yield (entry.findtext('a:title', 'News', ns), link.get('href', '') if link is not None else '')

def show_news():
    for name, url in NEWS: add(name, 'feed', lang=LANG, url=url)

def show_feed():
    try:
        entries = list(rss_items(PARAMS['url']))
        if not entries: raise ValueError('Empty feed')
        for title, url in entries:
            if url: add(title, 'open', False, url=url)
    except Exception as exc:
        xbmc.log('OpenSource Hub feed error: ' + str(exc), xbmc.LOGWARNING)
        xbmcgui.Dialog().notification('OpenSource Hub', label('Fuente no disponible', 'Feed unavailable'), xbmcgui.NOTIFICATION_WARNING)

def show_software(query=''):
    for name, alternative, url in SOFTWARE:
        title = '{} — {} {}'.format(name, label('alternativa a', 'alternative to'), alternative)
        if query.lower() in title.lower(): add(title, 'open', False, url=url)

def show_videos():
    for name, url in VIDEOS: add(name, 'open', False, url=url)

def search():
    keyboard = xbmc.Keyboard('', label('Buscar software / Search software', 'Search software / Buscar software'))
    keyboard.doModal()
    if keyboard.isConfirmed() and keyboard.getText().strip():
        show_software(keyboard.getText().strip())

def main():
    mode = PARAMS.get('mode')
    if not mode:
        add('Español', 'menu', lang='es')
        add('English', 'menu', lang='en')
        add('Buscar / Search', 'search', lang='es')
    elif mode == 'menu':
        add(label('Noticias oficiales', 'Official news'), 'news', lang=LANG)
        add(label('Alternativas de software', 'Software alternatives'), 'software', lang=LANG)
        add(label('Distribuciones Linux', 'Linux distributions'), 'distros', lang=LANG)
        add(label('Comunidades Linux', 'Linux communities'), 'communities', lang=LANG)
        add(label('Directorios de software libre', 'Free software directories'), 'directories', lang=LANG)
        add(label('Distribuciones Linux', 'Linux distributions'), 'distros', lang=LANG)
        add(label('Comunidades Linux', 'Linux communities'), 'communities', lang=LANG)
        add(label('Directorios de software libre', 'Free software directories'), 'directories', lang=LANG)
        add(label('Videos y conferencias', 'Videos and conferences'), 'videos', lang=LANG)
        add(label('Eventos y conferencias', 'Events and conferences'), 'conferences', lang=LANG)
        add(label('Eventos y conferencias', 'Events and conferences'), 'conferences', lang=LANG)
        add(label('Buscar', 'Search'), 'search', lang=LANG)
    elif mode == 'distros': show_links(DISTROS)
    elif mode == 'directories': show_links(DIRECTORIES)
    elif mode == 'conferences': show_links(CONFERENCES)
    elif mode == 'communities':
        add(label('Grupos internacionales', 'International groups'), 'groups', lang=LANG, region='world')
        add(label('América Latina', 'Latin America'), 'groups', lang=LANG, region='latam')
        add(label('Pendientes de verificar', 'Awaiting verification'), 'groups', lang=LANG, region='pending')
    elif mode == 'groups': show_links(COMMUNITIES.get(PARAMS.get('region'), []))
    elif mode == 'pending':
        xbmcgui.Dialog().notification('OpenSource Hub', label('Enlace pendiente de verificar', 'Link awaiting verification'), xbmcgui.NOTIFICATION_INFO)
    elif mode == 'distros': show_links(DISTROS)
    elif mode == 'directories': show_links(DIRECTORIES)
    elif mode == 'conferences': show_links(CONFERENCES)
    elif mode == 'communities':
        add(label('Grupos internacionales', 'International groups'), 'groups', lang=LANG, region='world')
        add(label('América Latina', 'Latin America'), 'groups', lang=LANG, region='latam')
        add(label('Pendientes de verificar', 'Awaiting verification'), 'groups', lang=LANG, region='pending')
    elif mode == 'groups': show_links(COMMUNITIES.get(PARAMS.get('region'), []))
    elif mode == 'pending':
        xbmcgui.Dialog().notification('OpenSource Hub', label('Enlace pendiente de verificar', 'Link awaiting verification'), xbmcgui.NOTIFICATION_INFO)
    elif mode == 'news': show_news()
    elif mode == 'feed': show_feed()
    elif mode == 'software': show_software()
    elif mode == 'videos': show_videos()
    elif mode == 'search': search()
    elif mode == 'open':
        url = PARAMS.get('url', '')
        if url.startswith('https://'):
            xbmcgui.Dialog().ok('OpenSource Hub', label('Enlace oficial:', 'Official link:') + '\n' + url)
    xbmcplugin.endOfDirectory(HANDLE)

if __name__ == '__main__': main()
