%global flavor mt81
#.
Source1000: kernel-fyra.inc

Patch1:     mt8183-fix-bluetooth.patch
Patch2:     mt8186-drm-bridge-it6505-Add-audio-support.patch
Patch3:     mt8186-ASoC-hdmi-codec-Add-event-handler-for-hdmi-TX.patch
Patch4:     mt8186-SoC-mediatek-mt8186-correct-the-HDMI-widgets.patch
Patch5:     mt8186-ASoC-mediatek-mt8186-make-FE-nonatomic-and-no_pcm.patch
Patch6:     mt8186-enable-dpi.patch
Patch7:     mtk-pmdomain.patch

%include %{SOURCE1000}
