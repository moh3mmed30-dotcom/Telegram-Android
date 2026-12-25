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

p='TMessagesProj/src/main/java/org/telegram/ui/Components/RecyclerListView.java'
t=open(p).read()
sig='public static void drawBackgroundRect(Canvas canvas, RectF rect, float topRadius, float bottomRadius, float alpha, Theme.ResourcesProvider resourcesProvider) {'
new=r'''private static final android.graphics.Paint glassEdge = new android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG);
    private static final android.graphics.Path glassPath = new android.graphics.Path();
    private static final android.graphics.Matrix glassMatrix = new android.graphics.Matrix();
    private static final android.graphics.LinearGradient glassDark = new android.graphics.LinearGradient(0, 0, 0, 1, new int[]{0x99FFFFFF, 0x14FFFFFF, 0x55FFFFFF}, null, android.graphics.Shader.TileMode.CLAMP);
    private static final android.graphics.LinearGradient glassLight = new android.graphics.LinearGradient(0, 0, 0, 1, new int[]{0xFFFFFFFF, 0x22000000, 0x44000000}, null, android.graphics.Shader.TileMode.CLAMP);
    ''' + sig + r'''
        drawBackgroundRectFill(canvas, rect, topRadius, bottomRadius, alpha, resourcesProvider);
        final boolean dark = AndroidUtilities.computePerceivedBrightness(Theme.getColor(Theme.key_windowBackgroundWhite, resourcesProvider)) < .721f;
        final android.graphics.LinearGradient g = dark ? glassDark : glassLight;
        glassMatrix.setScale(1, Math.max(1, rect.height()));
        glassMatrix.postTranslate(0, rect.top);
        g.setLocalMatrix(glassMatrix);
        glassEdge.setStyle(android.graphics.Paint.Style.STROKE);
        glassEdge.setStrokeWidth(AndroidUtilities.dpf2(1.3f));
        glassEdge.setShader(g);
        glassEdge.setAlpha(Math.max(0, Math.min(255, (int) (255 * alpha))));
        final RectF r = new RectF(rect);
        r.inset(AndroidUtilities.dpf2(.7f), AndroidUtilities.dpf2(.7f));
        glassPath.reset();
        glassPath.addRoundRect(r, new float[]{topRadius, topRadius, topRadius, topRadius, bottomRadius, bottomRadius, bottomRadius, bottomRadius}, android.graphics.Path.Direction.CW);
        canvas.drawPath(glassPath, glassEdge);
    }

    '''
sub(sig, new + sig.replace('public static void drawBackgroundRect', 'private static void drawBackgroundRectFill'))
open(p,'w').write(t)

p='TMessagesProj/src/main/java/org/telegram/ui/Cells/DialogCell.java'
t=open(p).read()
sig='\n    protected void onDraw(Canvas canvas) {'
assert t.count(sig)==1,'onDraw'
new='''

    protected void onDraw(Canvas canvas) {
        final int save = canvas.save();
        drawRowContent(canvas);
        canvas.restoreToCount(save);
        final boolean dark = AndroidUtilities.computePerceivedBrightness(Theme.getColor(Theme.key_windowBackgroundWhite)) < .721f;
        final float l = dp(6), t = dp(3), r = getMeasuredWidth() - dp(6), b = getMeasuredHeight() - dp(3), rad = dp(18);
        glassPaint.setShader(null);
        glassPaint.setStyle(android.graphics.Paint.Style.FILL);
        glassPaint.setColor(dark ? 0x0DFFFFFF : 0x08000000);
        canvas.drawRoundRect(l, t, r, b, rad, rad, glassPaint);
        glassPaint.setStyle(android.graphics.Paint.Style.STROKE);
        glassPaint.setStrokeWidth(dp(1));
        glassPaint.setColor(0xFFFFFFFF);
        glassPaint.setShader(new android.graphics.LinearGradient(0, t, 0, b, dark ? new int[]{0x80FFFFFF, 0x0DFFFFFF, 0x40FFFFFF} : new int[]{0x14000000, 0x1F000000, 0x38000000}, null, android.graphics.Shader.TileMode.CLAMP));
        canvas.drawRoundRect(l, t, r, b, rad, rad, glassPaint);
    }

    private final android.graphics.Paint glassPaint = new android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG);

    private void drawRowContent(Canvas canvas) {'''
sub(sig, new)
open(p,'w').write(t)

J='TMessagesProj/src/main/java/org/telegram/ui/'
open(J+'Components/GlassRow.java','w').write('''package org.telegram.ui.Components;

import android.graphics.*;
import org.telegram.messenger.AndroidUtilities;
import org.telegram.ui.ActionBar.Theme;

public class GlassRow {
    private static final Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG);

    public static void draw(Canvas canvas, int w, int h) {
        final boolean dark = AndroidUtilities.computePerceivedBrightness(Theme.getColor(Theme.key_windowBackgroundWhite)) < .721f;
        final float l = AndroidUtilities.dp(6), t = AndroidUtilities.dp(3), r = w - l, b = h - t, rad = AndroidUtilities.dp(18);
        paint.setShader(null);
        paint.setStyle(Paint.Style.FILL);
        paint.setColor(dark ? 0x0DFFFFFF : 0x08000000);
        canvas.drawRoundRect(l, t, r, b, rad, rad, paint);
        paint.setStyle(Paint.Style.STROKE);
        paint.setStrokeWidth(AndroidUtilities.dp(1));
        paint.setColor(0xFFFFFFFF);
        paint.setShader(new LinearGradient(0, t, 0, b, dark ? new int[]{0x80FFFFFF, 0x0DFFFFFF, 0x40FFFFFF} : new int[]{0x14000000, 0x1F000000, 0x38000000}, null, Shader.TileMode.CLAMP));
        canvas.drawRoundRect(l, t, r, b, rad, rad, paint);
    }
}
''')

def add(name, anchor, extra):
    t=open(J+name).read()
    assert t.count(anchor)==1, name
    open(J+name,'w').write(t.replace(anchor, anchor+extra))

call='\n        org.telegram.ui.Components.GlassRow.draw(canvas, getMeasuredWidth(), getMeasuredHeight());'
for f in ['Cells/UserCell.java','Cells/ProfileSearchCell.java']:
    add(f, '\n    protected void onDraw(Canvas canvas) {', call)
add('Cells/AccountSelectCell.java', 'public class AccountSelectCell extends FrameLayout {', '\n    @Override\n    protected void dispatchDraw(android.graphics.Canvas canvas) {' + call + '\n        super.dispatchDraw(canvas);\n    }\n')

g=J+'Components/GlassRow.java'
t=open(g).read().rstrip()[:-1]
t+='''
    private static final Matrix matrix = new Matrix();
    private static final LinearGradient edgeDark = new LinearGradient(0, 0, 0, 1, new int[]{0x99FFFFFF, 0x14FFFFFF, 0x55FFFFFF}, null, Shader.TileMode.CLAMP);
    private static final LinearGradient edgeLight = new LinearGradient(0, 0, 0, 1, new int[]{0xFFFFFFFF, 0x1F000000, 0x40000000}, null, Shader.TileMode.CLAMP);

    public static void edge(Canvas canvas, Path path, float top, float bottom, int alpha) {
        final boolean dark = AndroidUtilities.computePerceivedBrightness(Theme.getColor(Theme.key_windowBackgroundWhite)) < .721f;
        final LinearGradient g = dark ? edgeDark : edgeLight;
        matrix.setScale(1, Math.max(1, bottom - top));
        matrix.postTranslate(0, top);
        g.setLocalMatrix(matrix);
        paint.setStyle(Paint.Style.STROKE);
        paint.setStrokeWidth(AndroidUtilities.dp(1));
        paint.setColor(0xFFFFFFFF);
        paint.setAlpha(alpha);
        paint.setShader(g);
        canvas.drawPath(path, paint);
    }
}
'''
open(g,'w').write(t)

f=J+'ActionBar/MessageDrawable.java'
t=open(f).read()
head,tail=t.split('public void draw(Canvas canvas, Paint paintToUse) {',1)
a='if (paintToUse == null && paint.getStyle() == Paint.Style.FILL'
b='canvas.drawPath(path, p);'
assert a in tail and b in tail,'bubble'
tail=tail.replace(a,'if (false && paintToUse == null && paint.getStyle() == Paint.Style.FILL',1)
tail=tail.replace(b,b+'\n        if (paintToUse == null) org.telegram.ui.Components.GlassRow.edge(canvas, path, bounds.top, bounds.bottom, alpha);',1)
open(f,'w').write(head+'public void draw(Canvas canvas, Paint paintToUse) {'+tail)
