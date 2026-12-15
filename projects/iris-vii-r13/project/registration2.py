"""IRIS VII-R2. Local damage, physically indexed by the carrier or fold.
Five brightness gates, five block-trail windows. No noise sampled by frame
at random: a horizontal scratch keeps its address as paper runs through.
"""
import os,math
import numpy as np
FAULTS=os.environ.get('IRIS_FAULTS','1')!='0'
DETAIL=os.environ.get('IRIS_MICRO','1')!='0'
PORTS={290:20,351:21,687:22,819:23,945:24,744:25,464:26}
def cut(control,mode):return PORTS.get(control,mode) if FAULTS else mode
# Selection stays relative to the *drawing*. A first and a second release
# clock are both needed as the paper continues after the break.
PIGMENT={
 20:(19,21.6,22.1,24,.16,1064,397,573),
 55:(55.37,57.37,58.08,60.39,.778,787,517,632),
 185:(185.91,188.72,189.32,191.4,.574,901,590,467),
 207:(208.6,211.,212.66,214.,.71,878,527,622),
 263:(264.44,266.59,266.85,268.41,.606,785,617,525),
 310:(304.18,306.44,307.09,309.48,.59,1118,311,541),
 376:(374.58,376.36,377.2,379.13,.708,832,568,515),
 447:(453.95,456.2,456.81,458.7,.487,780,413,488),
 509:(508.78,510.44,511.64,513.63,.523,582,696,478),
 634:(631.68,634.72,635.74,637.55,.54,652,561,497),
 661:(657.7,659.86,660.13,661.41,.426,498,567,366),
 744:(746.45,749.88,750.66,752.48,.716,693,431,548),
 939:(935.23,938.29,939.26,940.64,.713,1137,539,553),
 1050:(1054.66,1057.61,1058.34,1060.4,.612,773,581,665)}
# Movement of the analytical sorting masks below follows a separate clock
# from the density of the ink above. Stops precede the arriving edge.
TIMES={90:(90.94,92.7,93.36,94.91,.762),
       284:(283.61,285.02,285.84,288.42,1.),
       446:(445.12,447.57,448.5,450.41,.86),
       659:(661.23,663.55,664.37,667.7,.94),
       809:(809.14,812.81,814.04,817.97,.118)}
import passage
if passage.FX:
 TIMES[90]=(86.32,88.46,88.93,89.48,.94)
 TIMES[284]=(284.09,286.69,287.4,289.28,1.)
 PIGMENT[376]=(372.07,374.6,375.15,376.22,.535,1270,564,362)
 PIGMENT[634]=(631.5,635.84,636.9,638.34,.551,956,513,502)
def screen(x):
 t=np.clip(x,0.,1.)
 return t*t*(3.-2.*t)
def slit(q,width,roll):
 return 1.-screen((np.abs(q)-width)/roll)
def between(x,x0,x1,r):
 return screen((x-x0)/r)*screen((x1-x)/r)
def course(n,key):
 a,b,c,d,_=TIMES[key]
 u=float(np.clip((n-a+1.13)/(d-a+4.15),0,1))
 return .46*u+.54*(.5+.5*math.erf((u-.514)*2.72))
def pigment(X,Y,n):
 # Local luminance sort in different image axes and within irregular lips.
 if n<141:
  if passage.FX:return passage.wingtrack(X,Y,n)
  q=course(n,90)
  band=Y+.525*(X-920.)-(746.-584*q)
  return slit(band,81.,129.)*between(X,247.,1860.,178.)*between(Y,28.,877.,93.)
 if n<372:
  q=course(n,284)
  # Cylinder outfeed: compress the error to the lower paper fibres.
  x=771.+722.*q
  y=661.-.228*(X-868.)+113.*q
  g=slit(X-x,289.-131.*q,254.)*slit(Y-y,117.,129.)
  f=slit(X-x+287.,76.,207.)*slit(Y-y-163.,18.,74.)
  return np.maximum(g,.74*f)*between(Y,321.,996.,91.)
 if n<581:
  q=course(n,446)
  # Two cracks cut across the blue ice. Icon and second snowflake stay dry.
  k=X+.237*(Y-538.)-(1209.-482.*q)
  gate=between(Y,57.,962.,92.)*between(X,471.,1636.,207.)
  return gate*np.maximum(slit(k,49.,134.),slit(k-301.,23.,100.)*.676)
 if n<729:
  q=course(n,659)
  # New paper exits through the open mouth, not the type on the right.
  s=Y+.362*(X-906.)-(390.+355.*q)
  k=np.maximum(slit(s,134.,174.),.84*slit(s+356.,23.,81.))
  return k*between(X,81.,1764.,251.)*between(Y,92.,909.,113.)
 # Bleed travels along the rising tongues. Keep the crescent of the
 # departing seal and the cool eye on the next plate.
 q=course(n,809)
 bent=X+Y*.145+45.*np.sin(.0081*Y+.41+3.*q)-1279.+364.*q
 k=np.maximum(slit(bent,148.,153.),.82*slit(bent+458.,49.,117.))
 return k*between(Y,152.-142.*q,1138.-318.*q,221.)*between(X,129.,1821.,188.)

# Each envelope specifies the source image, axis and its final clean exposure.
# Volumes injected into the difference gate become sparse around a moving lip.
HOLDS=[
 (43,'sun',113,1.09,(.405,.238,.092,.021)),
 (350,'foil',135,1.42,(.33,.712,.853,.571,.26,.099)),
 (687,'negative',87,1.18,(.194,.618,.684,.354,.162,.051,.012)),
 (944,'screw',151,1.25,(.481,.791,.579,.324,.163,.065))]
def pullback(weight,name,j,count):
 h,w=weight.shape
 X=np.arange(w,dtype='float32')[None,:]*(1920./w)+960./w
 Y=np.arange(h,dtype='float32')[:,None]*(1080./h)+540./h
 q=min(1.,(j+.22)/max(1.,count-.69))
 p=.4*q+.6*(q*(2.-q))
 if name=='sun':
  # Outward wake centred where the old eye met the beak.
  D=np.hypot((X-(737.-241.*p))*1.12,Y-496.-24.*p)
  B=slit(D-361.+137.*p,154.-43.*q,192.)*between(X,81.,1476.-248.*p,152.)
  return B*between(Y,75.,884.,102.)*np.maximum(.46,weight)
 if name=='foil':
  d=Y-669.+.08133*(X-4.)
  z=X-907.-179.*q
  roll=np.clip(1.-abs(z)*.000593,.15,1.)
  B=np.maximum(slit(d+244.+81.*q,85.,111.),.64*slit(d-266.-48.*q,52.,95.))
  # Keep the travelling strip. Retire the remnants at the end of the slit.
  return B*between(X,48.+392.*q,1960.-64.*q,177.)*between(Y,67.,937.,118.)*(.81+.19*roll)
 if name=='negative':
  # Keep paper in the centre exposed through a hollow crescent. The
  # delayed wing is split into two tapering, laterally departing streams.
  S=.001*(X-900.)
  L=Y-554.+.271*(X-905.)+132.*q-137.*S*S
  M=slit(L-209.*(1.-q),64.+66.*(1.-q),116.)
  T=slit(L+194.+135.*q,55.+56.*(1.-q),94.)
  C=slit(X-1351.+791.*p,198.-82.*p,151.)*slit(L,117.,121.)
  F=between(X,286.+551.*p,1894.,226.)
  return np.maximum.reduce([.966*F*M,.837*F*T,C*.744])*between(Y,69.,986.,142.)
 if name=='screw':
  # Late crystal fracture on a single facet to the LEFT of the instrument.
  stripe=X+.418*(Y-531.)-1344.+874.*p
  return np.maximum(slit(stripe,86.,118.),.73*slit(stripe-305.,25.,88.))*between(Y,64.,978.,188.)*between(X,511.,1516.,182.)
 X0=762.+513.*p;Y0=647.-181.*p
 rim=slit(np.hypot((X-X0)*.71,Y-Y0)-363.,66.,117.)
 return weight*rim
def negative(key,src,dst,matte,j,n):
    # Keep detail from earlier ink, rather than moving opaque rectangular
    # regions of old paper. The underlying optical flow remains quantised.
    # This pass runs only at the 32 affected integer time samples.
    if key not in ('foil','negative','screw','sun'):return src,matte
    import cv2
    h,w=matte.shape
    px=w/1920.
    cut=max(1,round(px*5.3))
    luma=cv2.cvtColor(src,cv2.COLOR_RGB2GRAY)
    rng=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*cut+1,2*cut+1))
    edge=cv2.morphologyEx(luma,cv2.MORPH_GRADIENT,rng).astype('float32')
    ink=luma.astype('float32')
    T=(j+.12)/max(1,n-.28)
    X=(np.arange(w,dtype='f4')[None,:]+.5)/px
    Y=(np.arange(h,dtype='f4')[:,None]+.5)/px
    if key=='negative':
        dye=screen((ink-33.)/104.)
        crest=screen((edge-15.)/81.)
        shade=screen((ink-27.)/60.)
        # Pink, white crest, darker feather outlines only where the edge
        # has real structure. Quantisation survives in the individual quills.
        name=.88*crest*shade+.27*dye
        grid=screen((np.sin((X*.136+Y*.349)*.714)-.35)/.62)
        name=np.maximum(name,.75*grid*shade)
        quiet=slit(X-1507.,177.,89.)*slit(Y-818.,187.,91.)
        silk=.83*name*(1.-.69*quiet)*(1.-.68*screen((T-.57)/.33))
        matte*=np.minimum(1.,silk)
        if j>=2:
            # A fading second ink, shifted by the slip of the surviving wing.
            slip=round((9.+41.*math.sin(min(T*1.45,1.)*math.pi))*px)
            after=cv2.warpAffine(matte,np.float32([[1.,0.,-slip],[0.,1.,.276*slip]]),(w,h))
            new=np.full_like(src,(13,146,147))
            ghost=after*.571*(1.-matte)
            weight=matte+ghost
            buffer=src.astype('f4')*matte[...,None]+new.astype('f4')*ghost[...,None]
            src=(buffer/np.maximum(.001,weight)[:,:,None]).clip(0,255).astype('uint8')
            matte=weight
    if key=='foil':
        d=Y-669.+.08133*(X-4.)
        band=slit(d+251.+148.*T,48.,132.)+.77*slit(d-256.,27.,97.)
        under=1.-between(X,-420.,857.,146.)*screen((Y-691.)/94.)
        shade=.245+.745*screen((edge-9.)/74.)
        matte*=band*under*shade*between(X,211.,1938.,177.)*between(Y,71.,962.,124.)
    if key=='screw':
        # Cross the cut one time in narrow splinters only. The next sheet
        # has a white telescope - keep its objective and barrel line clear.
        v=screen((edge-18.)/68.)*screen((ink-25.)/91.)
        gate=slit(X+.367*Y-1531.+711.*T,93.,168.)
        R=.21+.74*screen((np.sin(X*.092+Y*.243)+.607)/1.2)
        matte*=gate*v*R*between(X,426.,1413.,157.)
    if key=='sun':
        matte*=.36+.64*screen((edge-18.)/68.)
        matte*=between(X,237.,1483.,185.)*between(Y,89.,911.,146.)
    return src,matte
