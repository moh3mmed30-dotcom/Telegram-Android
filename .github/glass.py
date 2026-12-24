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
