import {AbsoluteFill, Composition, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';

export const dimensions = {
  reel: {width: 1080, height: 1920},
  youtube: {width: 1920, height: 1080},
} as const;

const Title = () => {
  const frame = useCurrentFrame();
  const {width, height} = useVideoConfig();
  const opacity = interpolate(frame, [0, 16], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const x = interpolate(frame, [0, 16], [24, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const vertical = height > width;
  return <AbsoluteFill dir="rtl" style={{justifyContent: 'center', alignItems: 'center', padding: vertical ? '224px 84px 360px' : '112px 132px', boxSizing: 'border-box', textAlign: 'center', backgroundColor: '#0b1630', color: '#f8fafc'}}>
    <div style={{opacity, transform: 'translateX(' + x + 'px)', fontFamily: 'Cairo, Tajawal, Arial, sans-serif', fontSize: vertical ? 86 : 104, lineHeight: 1.4, fontWeight: 700}}>
      موشن عربي
    </div>
  </AbsoluteFill>;
};

export const Root = () => <>
  <Composition id="ArabicReel" component={Title} fps={30} durationInFrames={90} {...dimensions.reel} />
  <Composition id="ArabicYouTube" component={Title} fps={30} durationInFrames={90} {...dimensions.youtube} />
</>;
