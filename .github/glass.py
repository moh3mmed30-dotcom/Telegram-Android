p='TMessagesProj/src/main/java/org/telegram/ui/Components/blur3/drawable/color/impl/BlurredBackgroundProviderImpl.java'
t=open(p).read()
def sub(a,b):
    global t
    assert a in t,'not found: '+a
    t=t.replace(a,b)
sub('? 0.85f : 0.76f','? 0.55f : 0.55f')
sub('return solveSrcColor(colorBg, colorTarget, alpha);','return isDark ? 0x24FFFFFF : Theme.multAlpha(colorBg, alpha);')
a='Theme.key_chat_messagePanelBackground, r);\n                    return Theme.multAlpha(colorBg, alpha);'
sub(a,a.replace('return ','return isDark ? 0x24FFFFFF : '))
sub('Theme.key_chat_messagePanelBackground, r), 255)','Theme.key_chat_messagePanelBackground, r), 150)')
sub('.setStrokeColorTop(0x11000000, 0x06FFFFFF)','.setStrokeColorTop(0xCCFFFFFF, 0x55FFFFFF)')
sub('.setStrokeWidth(dpf2(0.4f), dpf2(0.4f))','.setStrokeWidth(dpf2(1f), dpf2(1f))')
open(p,'w').write(t)
