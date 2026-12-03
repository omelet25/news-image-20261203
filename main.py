# main.py -- "Sum up 3 December's world news in one image"
# One full front page: a masthead, a UTC timeline band, and 40 numbered
# stories (8 of them illustrated), plus a dotted world map, the day in
# numbers, and a closing date check.
#
# Pure Python 3 standard library. Glyph outlines from the real free fonts
# DejaVu Serif / DejaVu Serif Bold / DejaVu Sans / DejaVu Sans Bold
# (subset to the characters used) are embedded below as a compressed blob;
# the program reads no files outside its own source at run time.
# Renders at 4096 px wide internally, area-averages down to 1024 px wide.
import base64, os, struct, sys, zlib

# ---------------------------------------------------------------- fonts
_BLOB = "c-ri|caW83w>`MyX+Q)-BuB|PgMeftNDh*7rlH9>N(RXw2uc<a5D;5H1VllRBtf7Ff+99SkR%{UJnyV??suo|t-4>$Z|0AwshKHivHN+?Iq&;~z1Lo=>Bf>!Ok6k%^`Y!CgD8iV70S-(s3&KjiJYC5av_T6igbV*(>d-*S9m<#;-z$lw<8|M_!_Q1qXY5+#Y;L`D%ohF<e;924KOZ^>sj%7GQJi(<>SF^-X2`#r9mQ(N9-Bg;>N)f+&?LvlNHY^h3D3%5NGlP$>IroURLsXUc>Dpkd^eRZWc1`iI;ln209dhCy>cieBi2XkeU(TO3u($ywOtYWO)Ltk+Qm1%2H;X?0YnuWwUa?O5fx4e2*nswotkVbh7ORVx_FFiGY_|4PLH46KQeaeO@l(fOJG02b|*Nv^)YS%g>~&)YHkFDgw(UgMbUZhjMv3r7RLpHRLGOlIv7Y0&1dZsg)L>&RUWBXagFq?P;?1p#?geKGcb{RcFxmI-kz#BD$kX*zo8~h{bdf*U<UgQfF|iPUO)#f@f(Qrr3cuX(c|SY56z#ogYiQB%ut_z&@1Hwo0<tGKsPG_`c2MOE!&<+Bp8o2J>d?!K<tlFSNQm!z%DZE5KtcJ&!Qwp?Z&p=mj3G+js(=IbR3zdTq`Jv?AZuJd#mUO9LeuO<SloZQ-_@8OX{N_*HzBp8_s{^r%Qj_)Xf%t!X9qp;`Pkjp6sGFMmp%`7pKQ->DI1`lb}1n$iG!)Ijn}Iw{9j<W1ftZTTJP%U$Jdt|sqtE?LJf$Zq;ePSS63gHEc_e$7g|v^;jKC4GwB+pO=?7TrtR^csC-N$Ic^pz~ITZegWj6F9Sdz~wBSTiW+L%FgjhyUqvf0sm?LNLDv#;7O!GD2>ENfUmE(>MQnK->~~S*skk`_LKf-M>K3-T0vWD1$CwF0e0$c-KuAGlit%cmPD6WR-I`jbd0^Ban?fHSP!jbL$rjA*UUCk&EA!p_JJI?l@gCrikC}rTaIZi*{#iGgHDw9bfZkv6VgxbN^46dZ&(f~YNaKu)#T^ajDNKbybr7T(0cQDi{ti)Wvn}=w087|HKK!7h1OXiddJdGUwul=^a8!EUs7IONUvxdxmFLJXxiY8Tn(;Cd~jLf!>6P{1o%2DO7vE6gLejh^3>otH$@3&rOb4lic#*E_noTn5nsUDeLk=9**x2)@@OB+eS8qN^{(8&n{rjJ!ezVw7xL7c)1F}KFLFBD!!O%%e#u6oN?Ib8!Z<aj(+8Yc6F8TC$%S+Um(i(QO$Ts8ZO84k9>*cM$7%_lqxpHYzRKG*D<9D;{43%EeN{q=w9yihS1U>xttU0Koix_|(oUyH4_%H;+#y5tw2apK^0uXx306ubT1&*y7%!L6wnv8AMd@cxq=&yG?L5CU_R3Pjn@Sn)DtUdNr1P;7!a5&dy}$Z=s^UM&cHb@Ae4Tve3uS{(lvO@R7J3(%>Tk(VuPvRuqSW(}QpyWRM$gG%&x+4x<gYzFFY|Of0`V=3OX7MO&qa^CApPVe=^L*|>%0!l_vSRtyHZ~tOdWg@HS<MO*Vj=E-yL~ARrYI$&!|QyIn@nirDmZb)FD)n`iAP#xKK-)AL>HuLUHs>Xej*@8bgml6F5z13YQE`<F`W7c?9AzjK9Y9OQF&HPiTl_2*pXsP#38iY9XCMZ_1F+>oO%&SQdt|$f{6stn(?>drh`QW}vD3v8D)R)}*0I%ApSOFf>N4hL*@l5b*BM53)M+n@kS<CEa6O-iS#pIbt&NvzVNGGA18?9Fw0%AlAh=drW3}5|f&Kj4|32dPp-vmnklEgc^lDr!t|%lsz<>QiR$E;ZUXEekgNr(;o*{{l_5DHy}>NxN~sds|8`tNhv&rvfC{xW2dQ+?V&jPgl5_Yw8>`Ek2Z;(*ci@k!?~^v1Jw=Zk1;-JllX6&Ejdt>Z`dc&0~s;JPRnY$ExSENPI@jhnQHRTyD0k<P3jvo1(`SVdw$FBNlg^Y<{%MuamerSJ-;Jq{04I8vb6Bi$c6nf-{WPYFO~g10iB_{-0@lx_S~A>Mbp{^&0?SHt2Rw@T5H5Y7?Y;ebDCT~ld#T`JK9GsAh-8xG1;VPWxkROl{?Z>enIa!DQV;|-;@1(NWSIOh+{EsBPY4M{KA>#4im`wDjLsGEk<8xefkIuXQ9rbX&O&s^&AZ|rhy=g0oEFED#o~O7igL@E%e;<k=LXh-i?m=1iI!+nLVDf_<pY7r&05ld92^y5B(11iOD9E!<x`_NsiJ@)Li_H{EaD{;OX)q50xR@OKNf_c?E4fkvsBE?#2taFaC_;H+cr<;}x6)0^<h%NI&ph2#XZ-ffS`_(u9V~FzO@Asf&D1?d2Y|)mN##Hl=Plf%@wf8mAX&fraQ3D@+GyUT6=I7bdbbG|&1`PkW7OXh3=NJ4&HbgTJ+Qa7Sanf8Pd)GAXz!b%H<SrQi`?gv!`J>3B31hV-e;1*iwd&~*BpKBZ%HmcC@6bzB?*sWUC)MYMpA(z|?z7Gti<r3kG>H~UQb&>ne*j><Z^B>U-s{Km;743f*pRkSpStr1AAH?M+ZIH1e<Q{BxUpyR%yPkFSZ<AGL&W9=>OZbP`MEkgW?d)s9m?8a|<E}rMrd5w4AT|Sb}fQTQ0h+gqs@|qu!_I^&Lcp?h*ru^b}HHF{P;)u=tmX7mly1_5$c~7upe%LDeZX4zsZJ2Ga5FqxQKDUed&>rY5PokF{)a*s{fLGETUSB`<*1FKU>jdwoeS8@1IYuk_1kLS}G?`D9KYfy%_wlmN$H*ohCX2nFO!jUv*jq^#uP4nwinY9myzW_~q$ig`_EhrPRmo*1B&Y3^+_n_g#z+}!k5a564Xv28ft>1P$z`NImYMpitk#3_CB)z<U0`Q<5ZcR9Ps87P5x(!$B^&6s0cd-i_r(qjk*l^h0&Ns}KLQjox*m4tBdEq6zE2AIC-~f4?Bqb6><zey=j9xJieiyJv6NRz^8X+@^JzAwYBDRlSDJ)>kxb!$uLrq#N6>(02BWx3u#qbVm(evdGE)m=&SE-A7ill&qR+WMZQyTcjl4{&B^GfnZO}CIxpt+!$l{awgnqZznL$ihZ6{ZTLh0i9c&4}J9cV$<eT!uBGt$H#%Pc6BS)i7lzDVBi;gZLjOHwbvcRV?twcnr-w(}O73Z?TFFR&~;RZ*(C68f$+573m{SH9*riA8*c2k`ei6jeBuOY>BE$P4HTUP*8B7OKztAkfbS_xVn6NRkGtB~LI;-U!-B&!Do*3UX5Z=yuS&@LrmS;r5_1oe$d4lVBXb60GK8!6B}NkGI8b`r>wDaod@={d;)KDm-o-9=jQj{|wWJ$8<i!v^HaU>oCn#nC^R+_DoEFESAw1%V~>c)xz?MVVSRZ33`G~dEST9c67*j9*@#bLqGUqHb28<eGB)%wk^Q+?Z!6#Y7c~wXjzeDW$ksTuTP}CZjnCPRfcF986|sVjKm_o46^!0`fz_~5BXW2F2X}BmaNo57{~f6j(0bXc>#{Q2adfgj^Dxo{Sf|z3K%h^)=QQkEiIc~((bxI?!kr}k{VKvcLRs?5XFJRa%gv6XIa3R2^8nJZi6t*dk`OZzYWp_UXKcfwlXD0*%}PaDZda!aeNKHnIwxqiqrWhPT_07jS9&OrcCr^P>zP;FqQ_BXjibAP6rpD<dV~0RGt2zu}riFNaX#%K5*MtG#C6E%bTbMuZAIfHwg3O;35wWzT!^73a%SW;8H<%&KT6Ce}dxlOOT$v3W(kh-=M;RnHsg0K@tU@r3i{dW|E!uQcwDpCemSAN@pk@vp7J1!$PKpS11TeSrgW>BjN~*=i>SrSkG;+pnJizhhRyMz?vSS1{jyd^{jY38PA2a906<D5tcI2h6^I54sOxk!4up+DV~!R&nt!J)~BKpkJ(9T6n;Evcx6zH2q@<1gsQ*-*OV<(M^3?&JV0N02|c9{8sr<aM%&T>?GHCL0Zwcl*9Tuu()GL-%~|yec~f^mvG0}}x=SnQ7dlNp(-XQL26VYK)Oj{VC)f_{Z&$UgC)YQ?riHw&z67cG0Q__cl3<I!BQt!KbVsa?aZX%!@4`2|F8>H#+lfS9YghSQ+rg7<3J<r290%##O;2zKoyKjn0=JeMX!-AP2e_whq8!J2c{oqv$y}e`<xIR5ySo!R`XjC3o9L%b{Us;*XmzZ&JJpHo0Qz7f^uzSQJ-z~q8&7F@GL?jXYtAKU9H&J8yGvK;G-spT+=15P1m5S{G*@1y=`xq5!k10gYBU$l^?kic>#Zp5w!w7Tw$fd@!zt0XN_sPH?PI{SD>>f3;wyei(u0i~`EBgLJ^3Cn?1@^^Pia^GO6U7Z-HjfT=*=v~b6H-yW7TY{wYI?)XGLwaUd8?{vRPWq=Ex13C39_xybg<T8@_0bwdM|1jk8%^x@s|SiHT4NyQw++bxH7TS}jQ=;Q-GKu2FG_a(aPtV(B?4R`N#RHRzd*r)RK--7&p;5m2l?jDn~{<RjfVWCLhX1U?GHvk3BN6NqOo$N5RfqDy?<f0q>KJJs;<QHWb04-@@YP3@<(vVW&NeT&ZVB^vMJ^rUyv+g{bovspTOW_j$S6}NR()<#)5t7orSF)L+htcX6gJbK<T=`Ks5OEs*c^_I4UXe_ULHG{5`M-Yyuw4Z#c4P}NFlI|KKRphypmitmjZb~jmlq`%6q~{|5tu}}N%bF2IoHUZ+GFY0+A{i-LWx1RHIo^~+Wi@?8b7>x}p{2E}R?|sZU)N}J-LLKRns$Z@?q&tFyVXM+pq*?1T<}(HVkhB*?`nBZss;R2P3NzvLKWQdc5>SL$WHXI<xmfA`!wm~Go><WBD2rr=RTc(_KEzBkK(mHfM<C(9_B5$v)ANCUXm-rLKX8E&Skebqn(7c+{(#p0hNp#&lhwcdL*B4c_iEb|A9aD^L!CWmkI)@s^66XIF_}D=lrH7LGqRIbK1_2=p^3-!SgZ1&pf^2!}T9;XQ{o4<@D@0lEBK_PgVuVSj}cwRg1NX_NJAwLRQ#PS`K{x0yuB1-{@^!uV;0E?$NjPL+z_mw7vGwhFVjr>#O>jJlCR{U-N2H&7vbUm99|IebD@u<tGixx0XTHTXC6XHKo6`kVe*Bir4^2W+V6tM8a1#4$XZGceJ5g+<LQFTl&dr(^e}+bM0l&*nMiEN9i?PgLX3<;<r{1=*z(a`6;+5%OQN*qwsTqIB&xAe+JV(0;azj$Tb;E|0$UMrBoXf9LvdpR9uVGavshKnVuhHU6y_Xaev7zK`U`+9g{#5%cwu^pe}rdTJm3@mvmGY6j4h$gJP#5ZlHSd12vI9AmNixPt8fg6%+y~zg&CLHXTXFbvoVDMI56mIIphd+WHCi(TzM0aW}?SbcH0<g;GeTNnITwy|lYb)W-6GmXj@-RlZe*E4nO~WRKjCC1}0_<S(fykNA27+Ey|E)wP}U){Zh4pN`kQ@}myNu20e=IIC<(=Tac^ntD{<(yQ7@1MO{@b)Z$yq1IN1**L@%7=NX4b{=VdU)%T#+Q4&Y6)&wty_RP778(P$ch3jPSsx8AIZ;;nbQzD-?ugW`jF=r`^-26YNb$H2<}bV#ulBY)+w1dae;pK(pF2R_HnlL<K?|sAhq;1n=CU@24gjSh-Am;NKa(S#hK}+xN@){8VHcu^l_L@G9I70}b2$n(upk0{W?Q0|gRcRK#phzFbfjkbTL=ar<i$bO08GjdoW^`z!}0nVpVD3YSihAl5aMs>57JMM$_70mzoGoo>Q1e#8+E8I(N#J@4?_IhM$xCxTvkBBR!tJDxvaBpGQ#>xEgL2;A&<|)jjyo&+{?Og8EXzgtw!f9KW(w(^p5^PJ@k93t;?ve4xn^el}u9vkK`;2+tPpKZvo`*BjoR1<nIjR?_2-+rqwm%?`GuhX5?-*;8m^-lbM%`aZ)Z%w~@Q2@ZMeAoj!u_n1@XohgR7i0=)~iuN6O~#*zW~TON7a9{D?oYQxgilf(3u+@y{gL;YYw-_{DWNE_2;?FNr9lzzvKC52QdtnYI(UBzScBi?|#J+B{05?v*w^nIw#c``{S%Q_t@hqRkq*TyOk5E;P<#WY5%%1vz~N3@Nshc=z8J@JWHDS?<&JHuMH<gfKjUaqh4IL*PGG{iOKI^Bx^>ZZ(psG8-N@;8|BuhH*4H`7d*a%t+T^)clxv`~l9CY0JiT};<8#U#3g3+WDSqI-C>?t=jTmd}EULb?YJ-XU!vlqX;bYjv?4(CKnjhk>fPXnL@J5p;senn@c-psnOr?JVD*tWeN03b75wuWM_`j$Rbfs(eR_@j1=J->E_J-{cSF2VNu_d8WL>lcXz;mDhQsyu>3okw^09a3zzWW!mseF3In43Mh|T{5i6HKYhmMX))iW2@(TElY=@*MI23AsxPB)?ESf=mf=y_idX7zK8Pc^uWKc%ZkGmF*ElHhtw`LPdPuYCx7t8=po`+5^gTTWvc9ifEsefmCG=IRFVC%uoU);^)+Wg?n+<>ZuB3!FKWp#8Va<X+pTOmy-;-Gf`o(I|HY-STEE)CIYgAXireeB~(u3e!Uke_o2e;%nl6Mi3w-r=Zw%{(`2>yZgP7VK62xh51m!?7d60M*==|?)lNuboL(<h+VrF@v?%PTZPx<PsEq?ww57U&>asR!sYOG^hagDbWgt>9NK;2F3XbmT-I#@l=;-}0T1H76lw5@kKq79@?P_q$rvZ)tD;T^IRfz2nEMwr{oCwnxtbr|gU#vpZ;ns(U=0e(nX(7|ZJte^cM_mO8?_Y7g(HP0=JP`P-V;r)WxO*+(F_3n03UJ_9{{lC(g7FX25UB~;)&FVCkuGw-x#&}pZ5u6@jJqlFE$D%`^yx^_Q^=WQw*;iIHB(fdgSP}*9!om1eX91++E+86=2Y9ey}waCA>RMDNhSieMZY(ty)6xp^`^5_Rr18S(Fj*$^4qPhB(e594+3(X_n>kD#9?#M+s4n4G4ewP_&89fneVVn=w@j62x@>%%;hVUc)MCS5h8Nt(}Baf0AFo=1$hlIEjU*UHAHMix(hyyUL$2~Yd_XpLCqCa>V9p}ZgjX$B~pqJ?|M#K3Y^^_N=t>i;Htc4ow37UyGk<Ez5F}{P=jn_2~+GHiP$+yrZW6>tZpiRy~oBV+O0Iej|PdPu<TMz3VfE}1;aXQy#>nz)(Q|*YpZP#?Dlg46$+InHF=T)J>nra^J3?I@@p881n6~5zp=&toRvxpaoLu`z38C=hT*F)Y9XVw|QsVN`!s_-O*c_Yqdr4ui*Ydpt}@O0b6Q*1UoN*rQ6j0@p<N?xQ7P=7!1MsUhbwDH5bm@n!SzNf=*KCx&d9i)u5kj7}?aatd0wH`>XKF+2wn52a~)eicS#zJongSwrf^>i_m?nYeMheq=gD)j-@nG)+Qgmu>gx8;s7k*3ihnhaDMhC92b7v+*ZlOOCA*=|K-nbnB?GeCFiDYb2g<hQpa#->72&E&69&5LaYceBY{+D38`>w}7JMPHyTEr6F8Xi31OSE;=2p`7|IrPS__RHcIlN|00sP}LDH)etdVaFc%v9`KeR;0crxGASn)r}CVFn!!sAq|>y3zJf&EK);}>lb`{WCOj9}v6$ZBuW1gP*dj37D#=fqr8ez>S34;a>33PiEZaFVc(c4*g8RG2qb1C%G#OYf4OlJ{AJv@vi5B7+Xc2w%4Q{N>xU6>LY+%A<$eza#gxBGQ&g&UErhn3YOF>^-A=-r<+-Y&}ZcAvN?V}@hgU)*jy6MH3yb)*cI4<MUxH&xBNZ*bOIKYSe4FBbqB^M-hb2yxcm-`0sJ|uMxFiL$tgA6>NOMSb315fv>PlKF}v$WpG3VAWB=qaqO-LPi158iHxwS~KD1Gm!xa=Njlu-f{ky{>2AdUjh@U1KlkEPbTI^^$gj=x7GcenV&KYuZN(X&ng4a*_7eA8l(HN`E9eY+E#@YMM(5%VWtR2jwMMD9NOwB#{D=j2}xXJ|LNRi4@>|Xg#&0Dd&`a*y7ogD4)?GIZK}_(JCzjqHT*JoJ|w;I~uRgX`+>+cdREZ#CEN*gGiExblkJhA6|o#dk+|ssoc^(<O#l$KlNjL$$ysAeqCx~d&Xm%_JD++_!TYU3EI*3!U(R_ogmQ5-oe~UT5e~!j3d_4=2&lQU?VN5P0~F!L;J$^X0Uf;r%e>7e@PDY^c76pU@HM9keVLoE!wI3Xd1*_TkS+;wE$&+e`Wa$mbWjOPTnAqgWw9E39j?T;13=j+=r@nI!@U@R_VAhP@SMW={h%}liUg|s4H4fe;EI<NYGg{nwL{Q-a=jZJ8FYg+zhR_0TQ;3WCw*+0F}i;ek`Jf@-?-QEAY)Ru;6)Uu~w(;*vWG`kOELaLFmhN(3cB9WykajNr94W3IQ_$RMZ0Pql{0H^gb3=a1dYiu1L5h{JB@;6`mV*Fd2`vTRZ?1)B|m#gN^4_)`H)%f>2-3f_ju&L4|eDVcbI-@c=E%V>LO?lH0sOPV(onlMl%nzAOtMkS9rc86jn)zqF7(_$pRDK-`V-PcmE{!DpnBd74jFM;k~JIR<rhLkDRHG?YhYApI6-Kd9gLbQ$Prx!%)dmR*-v16^Rlb%w139q-pcc3r!ANSnY0SMmy)&l_th?}C;&P=4~UvJ30|z-Lf-i5JRF3DlF$(!>Z$&`pY`zv%#{qH~;wu5e{&q1JSVhak?zcnz-a!0U%7o)f?-Khs3ML_HDf!;+PPcF4+KQd0gXc*3)TTRa5Pxiu1@GGZQ#QwC3P|D<?MRy?m1o?AaM19?biH6{I``C!c|(cjvHQ)w5@qy4xtHnz2nfJqp}v$a2eq+R(-MW4{hd`9!}&zh1i$wU5G&hr`hh7Zen{!$k5M>2_L%Wxhd1HfRo4`LpSQ$c3`Eeq);tl}@wuV>{vRfufF|GnSN%ueUA=nGi%Z&>slEIPoV(_qmBu;}VoY<nzv1mb***WvnZyna+GLFeb?%bJ1{vFOWK^m!~A9*K8j(d)42`B>x#EVexsT^+Fi#%ZwV0E@nZMgN9HU%;YYk9_Ml#xEd=kAf^Na1y^j?J=#QK!RVewNx?s(=H(K<#-z)VZ0QMTtUme5COc+d7x7CUU=hkSgW;o37?PLCvrb@xa%^WD%+cpp8@KLWQj%63`FvbK@!bIGJS}o+KJ>kg(SO!IVPc75ZhPeH99Bt=zz4Nc<Dt;WdKc-K@c?qzyiIfG_GgG>&fJ`;Hl&YZc7p**&QU?Da4&fwhtpoh-4gtq#TIkj774wqZz({zV`KW-*<B^{{aH_JOpeaf95y&XTK{+z?+r8p9B1ctU}v4<_Qon-)nZ?s&Dvm?e3FxlJ~-X)YWYes|P$r6YMv=WIOe$&DHDH6|t=Tibir)f72tnOLyxcU5`4RuT9ZdN@*L|n)33Grj@IZhsR}~?2-ktUOLGVDF~5RkZ19h2qb|o$YoKyE1&!$bv1?b)*LcT%YY;5%T9Q^<2p_*qZ9oJ6BX8TaCc8Ng=Ny0t%|0x?ub)0rG2c)zzkx)%47Rm{_vOOqUVRLuOvIXv3%&AWR~}pAwELdK$KO1ILir<W<HC5_nCamr}I{y#7liNPXSBz_nzF=TXP+V|JNY4^Lbv*=&3n{J!iE<dS-{{zHOpgHiu>aRg#dfqt8FFdvwx{!+dW-Q=3j>tqb+B3e?e3QA<sv=DGuMF16QQP^C3!2n_I46&!vdZI=UdN;c60d5_b|WUe4XxQp}x)pkO~x8>iZwPcXC@+P)%g!Gb+WC*r)GHCTZ%_N&ZsRy*ZB<d(w;e{~58?*)vrWgF#Ts;MMc3u<pf~C@PRzZKXF8ZBK*UzDHm)ddA>OJk?DYP7Lz&Aud-})&!=FjLtC>#9|s!HKdCr%R@%Y{NqxK=2hyM+$&<j@8FIP?eq5PHJ*V^lK6B$FC3DW!i*Dp?+rLK0$<XtK~hS}Al#`-d**s?c|OJhV=qho)QJP+zMRYHZy@C2d0JWn1d^ZJVF4Bfimo^(l7WJG%O7{*tHiEOy=V+E-rG7I<mv;jdW*FJ~$IHT}&?Ax(?ubkC#hJd>8d3PKi^3wBF3*eMxpJEV~<k$g5x#G3FWE5Lh<p!QDkR9(&e!MW|UBG=a#t|}+^HSB&#>~?X<#-;cuSAu`859izkE@T{i%qvmg2dD@?44z1;;DQtmzLC1Y$I?5PBQt{$vN`A`KL$<ZQBX}Y2PL&ykXK`a%sM|vqdS8a^-7S$QUq@00<+;k$hHS5?9U*B7YGV?r=YSg3R?T2V7NaEmWGN3&HXX1?+(nzgs*t{@L_ux-fkPh>#Tivg{25D)nCKQbZdB}P7QygZNeM1Sa`cyc(42vJ}z6rzsS_^J?R*zlnc^JnxH8E8Pw)uL1*3+jOAIuQtlh<=0?FU(9Xn}DHj{np*z%%F3=)6M0;o_TEs?9O{=&fEe5^K<%Lk$5JvD{QzaWsllt(|BWbRzrNwd*YWpABq<JBp8q;ANNf&iB-PJ?vdY3a>8ZKk6abs)EeQh+)vZcJqcJXmL%Ma|nr1Rub(Q`^Se@$k4J(O;Hx#E4%+(&Cgp9&8)PZ#@QWan~y?5ixVueP>`bA6fZ^F{X1XL&B4;7xsyzwMoUlQ;BpUM?h_BUHdcp+<HyG}w-W7TNmHcAFAPu#TapRwO39K8q=#-^SF|88NN2aZEQ&8xtqzWBSR`m_E`brkiAmX~~H(HF;x9Q63TVGS>;+=PaQg=wWCTod^x0EvS!$p%-YJpQOINkUDuYYUL@ZIaT!(eAQD(1AkHacrtm%O+K>c@-^0b&aTNFJF8~jYkJ$N1t4(BL!8#O!P>;yY8$Jroh+Yrv*g-c??SJi(vJG2w$_!}NT;K|2ZL-oX-;jZDYUXY))MjyeEGMU1s?qsnF6`hRbQ0Knp`sIi*PonAQ02SOJ?DjXtRB_1UJztTn@tSRqf0vbO=4y8FU+Gc3F2qvz(?AdXIj9yE$S75Nps0Ye#2n2t3_Px?!v6v2EiRJHQ$292bU{t#0?Z4QMj*(-yNKF4y~u{5^KzfROV0u&aCEAvS_TQw0x+fLIzvu`oReTGA7|HpQY%M?kPw5yV<&DBr6b&jUD~@P6342#Bh|9KjPl!^^pWM$}tJP(NJ`R^3Zu^;d}Z=d{Su(posP9afo+S|hq@9VoC^&SHbOBK&D58_QE|9B)B9k8xmw<W-B6YSuwISR)x}m1Uk4lC_prcIZEHP%q0F-3xEM0@8Ja+=b76pt&Jdo<Z<nHsIhV+FrB6ch}I)IJX{f-F<a6{P%7hj}x4&*CB78>Sjx#d+ilH3yFKj@>voqV!5q^RkxDX6>&1gYjFJ=%Wgl}D|X+KpcOy$jC$P*>M1X;yS<jKhWMT0t<knSX$|j=Hr@-CD3+gjEY+d`*roy4uA&j(%77>mAe|Gyn5S`v<9f>vT6*7ORsA#Tj%u3bv!QW@+g|Tz=e&m9@;vt3-ILm7Pi;Froz3$M*45Kn4Nn7$l>+l}y=Bkzl-<%@c2Pev^c>{#7+a=&Y@)Wap4!Oj=o^+_U$+o)_OceWl$y`VYgTlkmu(tq;1hXhhvhQV)DO<G&C|<LFC=e!Md{*orMfqlSG_%ly)&PKiP?fU(%W!txay2vmF{|BI_R&^NA{E^+d1lGpHm~7Mis0T<+t3F5r!_MZl)ORO#+uoR6Uf9X`-*;89pB_a}4MA?)2R2(J3!No6yYPv0K#JzNZGZoJ!ju%4Rj`MN1omLE`uI)8M8K3$AL#AW{B;AKVi4g@F{ISNKmV4ja*wC(uZEzjYwj??A4<u|Z$o;q3GiSD}O4iFWWrTF+~v-;|sOLY*dQ>20Y*qofB7m3cH+zM?^LgN8yszpZm<j$Xh5bJ9NRL090`UbIAh-7`Y3)Z=wN97MBJa{Er{<tHWH6D91owSnK$nSMuq@ZZref3YTLv5RrsmwlZV24Rl!em=_5c`|^khCQ%;cEuLiN!w|A?1HVcry$rgHpB~AORs9Lc~g7EJL^5~2O=J>OMRU7^+_P;$*Ry+M}4Hc?{U)GTSI46hx5$M4_*0`UEuAunU{h1r&&!NX2}@hggfda7@%_8Qf|P=Ea8sQkb6l|9>xcG8Z_cEZqC~|7u54(en`h9J#CUIXg9rSxV%r@<tVjMrN&y38fbTFsI#c4#^YK7b=Joehw>k3rEr#wXqm-QyiK6PwgkJkiOIg<Y<7aH+9mD=4?Kfvgkt4C7)7=Me^VT8J6K22c-=<t>L2upWu^mG2h2B+Q`vj`x^3q^_9L&d>->{F!D3BXql>Kq<KOb+TGma++7tZ-mNjfYS{eJodfR*Ufeo_n?M=I7S)f<`fXv?RRduvC#Wr@7zrBZS{XeQ<`4)J98qVP-amdGXgdfs1z7Gfer9SjeEu*io%Kn~p@o6?0^}N=*+kPD06|dyv`8+dpRT+Ei4eg?LL$!~zHK_b4z7qOsi`7Jm<nkjXenx-sOS;3a>3qM19{i_P^#_{HA7X_MWUv1zi~N?v`8BEOmn55?!Mu-fg74vY-@@~JCDL;?H};WS(z|h5Z%EI)3|;cf^t}^pMk`os`)Q(mMEz_MwFlkT2Ul0Nj8sA&QXc(*GV6!*GPpgt)<^y3AeH;X@-6n|4L{42{@-np=ZwInBZmR#`DYP;k`p7a9M(PpDXxi8+yaFIG|F~F!1cUj1h{ui_ykJ(Zy!@O0z6`O1pnnRPa?o021S5JJc;5z9}|nhj)16Es4G*y$PX>}D<IXR*4LidLc4(qJOk?g#-3pIFWW3HX#Ks4HS#7_#5;p_`|7W#!0o8OX{f-KsKAV<z)L<#*2C=#^R`mQYv4%o@ly}+S>*Yb_BpSx@%)a}<>8isWA!L1a0)80{C}yy1{{kD9Dxd)!83U^DiB_hFQ5X$sK8vPz=o*6F{r>#QGr)cZCO!)ZBc>mQX@S~ZyDhrOQCo7K=m!AS@271><R5biB#50QEc#UBcL%p4pONcm4|i8W@{*^H4mOxD7dBZVAr-mq9y~o?gG0Gz@ZnS^n8;_^G0gTgJ?2WqV1f5ZqrrHPy4tRt>sOSsDFV)tARlm{EIy+gFWZbT>S-7ATNDuz3G~L!YLtFDti`4l?J@oNAN9QE=7D7T;fUj#uFhsZ);bu=Nho*HLzzszhr&<q{aI_dkS$`-52^CAK`N>9n}s!W6Jz*YjsBy(Ta{_hEoI{Yt^Di2u+V7){jI$v7zZvkX4H!7Igyrm(1A_1yLQ%&y@VXUHV^`0==oFnW_fO!tV#og2}=6z=0qxI2^PHjs?|%Q$dm7ryxu4TkvA=M>rh(75<Yre2r3sFH+|4X(|*xN)^KgsZsbl>KfihBf@)W5#pBc_jEA)1O0;c+z<c48vcV*ho5n_AUPKZa&W1jJii{a<Z8hvt`)52y1`MdAN<1&&@LNbTHT{akh4+5N`?q1zoZLp%ge!bc_El66g1=eK>@xT7#|J)#@oZ+@dx1zJSO}uw+WBu(&2&pLbx0K9BxM&!!2o8xH&Zqx1gfo*7QQSV{k3pBiI)n5G)Ii4u*%{p}LNP%kaN=aHVaG$LfVB5^z`v(F4ngX|4v<_rsxOh=Obn?9?;a|KCog9;6DT_+NVz2xv_NJjAm_fX~!VQv83K>3?oo22Zfuyg5|d6JicU5gQ{BP;AWJD9A@d5gRHS0h&))x}Y2A0&hU~+kjd2jDn~^3^ApluK2Pm9#c31Jf>?D37m+9cjgLkSh4ng6bYfVQN;Ss5d?|eHAv)jc9hrQmII<7Y8aX$R7GopCnka~c2P^cOWiFS4Y#^9*9Ox@bmrr>lODkk=CnWgEwI)MPtONDw<PhRFj1vtiI<fdURuj}QJv(u^)Q6!3m&ps_NR@tv-T-i^P(+rv%wIqb-lV}^EP_d<8+sg)QLVpYlA0~gC`T9R8~Q$^!GMW14<>6=ix`NEeUp!ci5-A9F}0Z)q+xa0X%v5e^4qBo=gIza)76UDVOtGyn}Oc0zKkK;K@w1QEGrE`-3M}fhQBN-sIF6f7ga)41?9SgVhE?GZuqpy#IemGv56lG~@0l>kZblV7{s}3WE1-@bWZxsd<`6ODzelj~b$ebkGLUPqu*WpevZ2f<gb2OM6Og<OO-6x8g5-JU{T&Qq1?r06z^;entKPE7k@pzK59TiB<rN*w=U2CYbOWKHPJ7eSga{`6LL9jp$p)t*8HCxk9WLL#cF5D5F*iWsw`9%<@$zqs$MzB0WPXrE(|<?0=Z=`2#-U*LW=&`$Rv$9eo=(dKG8$8B9Kie)HD!omZxHo*bR!3^lQ(R1B6bjb#l2{VBMs3xaFZ$U8@M9GsW{dE}|qmVdOTs^aK%m8R33np;n3X}zko^)Vbuj1GYpn*%TQ2^{w!E21~x!IHy^6-R6iFE#>RYze&B4tTNC7Gt;dF?`Qe_^}gSSa*6wUFCIkvNzYB-T_<GP4jp!m48ug!GG(;V0)pePU$jexMRLwpZgBW>+7tcFGLEDwME{=ws}oEj&#1}3Ni4D$Jlm%$!5Zfb%Ylyjwt?;o`FBy2(>xMu4xB5t`%*YX0b&Q*kHM04dtlim7V%rHs~=~rpx4Ajg>iCQf6VNW<{y$auh_3BbC}&JEHq0N1lEa$<zPVeOsaXPD1zHhVFX{-8V0~Zx3|ejp)7)k&jjX_wM`u^gPTYD?@3d4e~F&KY_LUjhFf%?(7@5piia8-jNP?Y5KrJG}ulf-&Rm5>rNRhKe^rr9-0T>-C(EH3O=+x!8}_SOtgK$2)iE)^1Q(SuNgsjhi4A&vWMYs>{$4Ktq-5DDdCIOHGIRWho4%mAeqGkS@n;gl%5Fc=@&tFT@g&s>A^}J9PIu7Ig^@%LP9k(^4rRf<tIxkN35iLY4v4|b(a}7M*7+Usb}k8f5-o4gF_oWOQd)Bg8t0U^{8ajucWkYmU_BEI_X>)q~m404w6~gOjc+y*{Ct{xty2nsE6&*dN>-zzZF$baS8eXYWFB=_iz6mb-N37yAfvjeS6O*qe|oKB;@){FJ*zh>?!T8XSPGw<dqQfgS{|(Rw2vb`Sc&pp%*=!?)DdSg*`_N-_%$;qfPB=tz>JppuM9Rt+yt(I;iK|@=(KaEBgJW9ML~D^;Pg&Zk?(Hb&ZzPueG9{)jE1xTNr6idr3!u+vZszU2kRdJFBF>!t4`L;8m+_H4$Smo@tfr6S&laR>%^;b${DSp32B`>TNHjXT6$!?F}G^Tk2Hr2%hV%HNkN?{>5=keH7Dn+C#Nz4=?57`~jEZfn1L3aaGQTzhk&H-QZX{#$&)73up!SVkRG?(R`iyN>b`9MW~gupr$f`8p;-GAQ#~1jhbiy<UxJvsBzRwXV4H`OOy0#Sn>q=SbwM8`h-qei2krt9I|x$s%3_&&%&J%M_UG7Xs_@_OUe5zh7<H3{$2m%r+P(_=xIr--$-s<Cna^JRMj|XsCA^BzAC-tk&KYyvX%dVjyoo2cr|i(r2NAzG&Psie4I%uv1)U=tNrL_%<7n~r+s>ecIY4UnWdsl&{rF+BP{N0+KLMO8dmq1C#B0?h@N<Te%X7&5>Ji(FvuA6xpnAw34TUGepxE`4H@KjWV7FsM8B(<{HDGIPcq-n>yLiaQp29Vg+zPb7u);R+VTUr>}|_zYb>>WXCeCy*7F~|?rHV37sRnu(skZYXL&pAk0Wd3gS4=Z(ik5vzxX7H_sKF7u_wkgeYE8DA(G7d@Lli7XT2%!^&0R<C3%@==Q*C7C)r;-%6{g-_AU3fkGY>sN9@OgtT}vTWgcq<cq(>%z6meKZg0}d{I#CM?tja7^>ay~YhZ>KN=uz0lXRGDMe@dJab1p7KBB4gF9};Fxn&jQthJSWHcU3!Y*}clWwdRT&i1XmVaFw}otKdP%87P`zqYHq*b=!5n5cyPh(59pJ>^sS+}@)(Hj4UMYiewzsjMZZ9D0dT=%yg7!-D%-F}Nu~a8-6gm5oKL65J3D{^Y&Ea~@C0xGH6a1}jF*yg5@Uo(gF{6}(V00&h=qBCsKlAOMtcwFqp89f-i&!$txWtH+}tdMmVtsR0yCEOm?`LDoeP%QqsB?tD{n@Lm3mAMrXN9waYv4ave8p%WkBv1g?teFgWuR#wn_`JN`oJ#^S?6sJw7r%tEt`VHa(inCW~sMVth=&tkaU3lMk`pS;bS-XsG@sKluw`+K69^{#kdpY?x&nG!NzjXKf5cRQ9B!oIg5$kIrkS6HD<V$(0&*#2A5o9=k9zm0R>s4rx=b--f4>d%eEMXs^NA{<Xl?fi}Be?l3aPu$)njSlRGPou4gU6`!ki1G6p?yn&1sd@h8o-ljF&N@IZc2~23K!!N+>i6}HqL>a$R<swIjV$GGHef)e9zz$t!NYpel?0%Z-&<@6G4CwjrZ8#Rul=6Jc?Lqk)#~cD-oaOL(n9$*&aEBx97&&m*eGRQ6xygC}J68FY8e4&*89^;}K6dMNDyz4NZ<BAxX(7Vq;d~b1gldDYLAVaa@ifJ}v^H<Wa;@#0qwopD7-1O&vvobdDmHaZT>)bgO{bkBTC}yG9XfyD=`V1w9GH`no7cTSgIU$#CCRUK=ao$Pcei#3QOjAQNc_7Jeg&1W6M`Y-Ho)f~K%WxaGPi61;U3v33;W<gy4IH&%~CLDbskL|kiIeA$+2YZ!<9ECQ6&xCrpkOi|3@5pb;gBj9>oIRbp9P2~3*lh77utnm>*SM`e^Xe;9*2;ZkIK-=gqn9<6}FPH_@Bz5E$%sheGML#Y5@X3C7*YXI0w!9?*-+<EsLTRXd^yf3sI}`i@7F12wX=~5TgLEC82em)JojOE*vCxddaX=RO55!T&=w<E~>MDa^g2Q%;HiWuTC)+PnLW^<(Eh<H^mqjIq6cLevd{y%DVad+%lAf1J3Z5pyL-`?h=PTTbPjP+znrrZSex2uYSssoK*p5qbWyD+<C*z8ApKH)XZb092D~g9|Udh8~4o|1Ic_|Iz&!`6<p!R%;TJRHUA}^y87DXqli`X6Ganw@YqmHr(XS@$8`wUHz-)W&dMJJ4*UHUSe&@6Oab5o!NIlUI)66l%NWwBmIvdoBrv}hEAG$l2X+f)+ypHWt$8i%7Q>!La{1y}hxEd1`^3NHw5a9nVYYX{Fb4<+FkN>4XnXpT`;bo<t{k_OWpnn!Qb78*h)s1H4$o}8Y#b7jOH6vwk@7;k}JI7#pFJz6g>(q73+KTBnLF3nKYJ-}~6xsOcb#V{fV<XwIuOQf*8kKK<TQHv;P0nH47QwD!G(A3&ZT}MWLQR}KMmy?inU+FGcs|O(GPRKw#C(ZR|DXYIqI`p3BiY}qQ@Dcrqx9VwLp+|X!?&lG@i+k#)+)7t-U0uMHbRw730bD@a^Q&5iGiymsr<u^xBe+k$n{!%A%WqgN9%w~*g}uf<px-^Q>XOrHNGq!bIa*P6T4}ikBbmZ7Xh{p{TY66i=^34^U+P+20{b~s4{IYxw7i(%GrcNDsIzAiDhE3iOSh2N6(R_w;WZKHc;2g9_%fE|`cw*A8aygL9`%~+wW{*mYG@&=rmd~KPKI~gY*{n`p7xpEw#<6eUWe*yrQ>a&Hn(Y-*Otg5`xtF?3+}L88ru#@W83+xZQ*5T=G|=xTIe(s#z4rbR%jfr(^$()t@Rm|hvdqxn<<%24xVc3;I<Y5p+86K+zX>PBe*NAf`6nir52~ce3=^ZUL5`!Si?17g9=f^QdM5Vm-r*zf<l?ho4GA-=Q6yPU*@AIkBgMRw`r#^eJE*ZHbmhVsZIT)3w4$8po&!}fp4j~T!kofa70eDyvj5XY&b#t(;}Trn{+W9fE>H3J2<4@aX~%KP4z5~)r*iKzw#x$ENQUuZ|X%Et!LqgkINbTPQtnaI(ofU*TvdNC+jHfuk*E~ex#Lko95KLNV>yFxa0Dz{wS*u$LkU4qTfnw-62JE1LWjlVVIuV+J`S{V?L^-aB^vQyWHc=a)j5*YW@hxz6LAmV$jQ@pi?VbYGjo|Nj{<@dWF{O33^9&QeRz7&2%cguCbI?>(VP)kV2Xycq)l-<h!9$76ezMCpNz*>h)Q0n-2s}`8`UC4w?<sR}NL!64f}GPSP6MM#pIxg=so$%t-D^{rCga=NY)HG}IHFwV%wQk+PqrgG-j-N!zp)orLRrpr3$8j&o&LsaQ+G?^#wpU`6<um6xK(_nyf6_Ysd;C0LU(S{x>$i)GV=mQoMu-$=r%`b-jZ4lrFF>v&D8!(mbSqK-RhcWtVpwT8~cl~quGTQoUr+9N$EzhH~ML&C2^9lwLaip8PT)Ju{}e?k%b$k%bOKj>D}^GaT((|EeZ@i1+GdM?CmG=>|=&s<x!a5Z_GD@i@BC~3G7U*u}Mj%$ON8}Xamnsb1m{^p@{o~O}HFz^cgoTl;-F!43&B8D`}MfIV&YD?_Deg|(gy(zoF#tC@s7PVIazovyJ$p=qT4xXeAn79R)xGQ$AAKlauY&wB+=yaS&*JzDfNzia&6r`h~SgY-6m{x+_$v}nWPt?zT)X}@Br}n6;oS@<dIO6>{;`edH10YM^r0krV%Cmrif1|OqpVrbw9P}cH)yW|JVcebi@-iIp*?%2zW0<TNGz@KHvOGea<fV<UFZ*>o{if?#K#95aHrIhk>W`#+A4k03%JTypZG_s|gJ<3a-|PqP{Ap=4gFe+tdQRKp$VTB%NBIUh8bK(Hl|)mns-sY6qfi+mWvC97)jB|qXivF^Po&YtT1u<o@8a4=vqpb$aIyS}`Z<d_+KqZzj=CC)`f7_LD36#y5A)x;7kAvo`}HH<tn+y>o-kQE@nEga-St&&C1Gv|qgG2c;Lu0o(BJ&mp<lwGZ{k`!mK$<YwCRFq*C8HES0OhK@M7A;o3U^EX#(2rK>i#1m4VtxdGJhI9P(Ji<=~y&;GeT7lRs&UCZXAyl|Izsv{S25f;Oi6Xc;eSPcDP@(N>3IW+Tz`y4h|)p*M$mtr!76!F0aEbQT~7yK`f%0DX{#d()phicaus`kX(cCA^C!qA~|S8F!MG=q)LU9BhFc9D^ME06F*ta_}T_@DFOPN*y#Ka<C{|Ky{joBVD9Dz#+qE52*08&ZpbDoMUty=RymqW;KA<IKAbEd`?eCz&q>p9!=MC)JONgYp<dTI)U<NCrX2abSU<xau134eek<10pG-eZ;B%s|3)$%L^3Y^7vEI*KgBnVv5_;uH{XJ9p3qXwPg_wnC-7vX0l%Wh_;n;>H}K7T@XcN%<9+Z=UL<3CB;#Vl6IMahilV<}(~g!*r=iDg){}ZdKh--r&5~+6yi(Xo$Wx^5UaKdQt*N{L_csPyGE&|{Qts7$aswRnqPEeZ;G_B=`d&~Q6EqWAKu9;rUEPh=a7cFPX(Z(Z83!h64<@RN_$tOBsEJ#8h)?To-lH3Ny)NcOsQ1a*i-%}^?g0hXMw4@6`JL;?UL@vw$b?wz!Xu`NI>0l)A!g7Q{dIM3Bab8h?~2cmW4;uoe4WhqEfVMP(#$`TioRL$p~7B)5i^*uzhJ_y`xL(DBlskw{b6sx`@9<O_JX{_Q}H%?z@OVGjz?dQx4d#80!%YL0?5bZQ4qZuMJzpwKzGxd5m;Vm{0KJE-*%SCiDRItUxL%f>b<xKo?FFNadZC?g8mr4<CkF~@9{zZhi`>qBy}i-R0zE+-67rAhhCCfp(I+=pJKg<)FVQI{jH?#1`(#S;=v^=7<^(mf{~UcsAm%7&|BeWdMbQIw}rRqyWz#!FFa0bg?nk{a7(!p2LFbu%G7WLX%H?a8N=oIdbkpA57*$y;d<OW+=BClyVA4pAUYbJOh<#RTo@=3)a7zPDXto1<+?#KZV`UMUBkcg!0>sV5dMMR4e#ZT!(Z_3@TYt_ypC^$Ka`m83dt2-Ce^}Ar5EDt@M`%qyk3rlKbJqk->8L;Yo_pTS~UDvs|KmGQBX+R1$DJ&5U2fv1v)g?ts{fqLGbDR-$C-0*AgQ@id6moI=M$09QE|PjOuBI8fx~RH3a4UW&}{~@eyb&bl|cGO-M?;BW3JG>14TOwv~}@u;CA(-m^iy*R)F78v<&U71WJT@CWS$y{wP%=Mw1cJIkaWSpl7BrL{fYS=!#vBvwbx*_*P)P``F33X=O##Ok~VKy`CviOz<UdPn|%rcI$^wJ_{Q9UM+a2(ZE03|HUKcOk%5YBt@VNi`k^xdU=-m+S!jEkPWu+oh9!Dz)?@DTd?BsM91yhwxw8fv;*!J_ob;gTBb$%5B~yhoN`Z@aHlLHn~xhYnnts)Jx_>ektdG51>Onm5%#T`pG|~-+eE(?F7H*Kk=)el5(EN4H3IyJPg;T`Cfj{Kjqb+y>&j7H~0XK{6x=cuZim=c)I7{;r=q-pM)E^;PZt02=12z_k9`n&w=NZ!1HS2xvf!Ikx6xo;@=WrgfuDg{~2MzM={~!m~a9n{3|AW2NNPp>}5<aA0}EE6MhRZ7UMCvJ{zwu!-Usi!kaPSEtv3TOn4n8ybKebg9(qtgnMJc%`wr+m~cMCmoX+x_zougD<+(P2_MIV%SI<wFM|J=7{>>Tc}virHwJI=njkMIBg8Yq*LYO;5cdFuH3~1{vf;NmQ#g+P3Adw*;YPGGT$2`tD^uTad8!dEN7=*WgK)TFa3NeR*cq-9ydQ27j10FAT8H}t6~d!}3PJPWePCsfKiCjxup^up90?x^62sew!XHzP@CvFOUP|r5%V=Que`D`0psc#KZP8(K6)u5bg-dV?ZXq}!KuAH53a&*3_X2{u6B2?23jqQoxC98n-Q5ZZE`<}Ey<Xq@<lK91`}h8L+i$<U_S*YDX`NYfZCPv1IYuA7@7lHITpAJhiM|gkrA2`?v@WoPwg(Q-;lMdM8@Nk<2Hw&gKRG@0bI~)u0=@7X(<?uQUi;JND?7)OPJ-)DHH7H@+y+Y~ZH<6D5Cm9gSrEEepQFDKnxHlk;8qAE7ea{E?pVQMk_m=$8Z2nE1lPHPOk{+>f`5t2e>&6u<h0Z=40Jo$a%e-;tR7ZDC)($_*jnfo>#iqlxZbj9`Vv<Y&$d}AJ7Zbxf#r9e6>}M_tSf0By9le~I$CA-omF(3>?3yxkNK9z%V6PNNlW0>(Pv&;z39d0HgAm1_onF}Z-GX7%k)EUwR+xqIpb}R1>OdV4r>|$x#l56dlZCBbiS-}@8p7eC2!p`P3P`wad$&Ma~HI=JF30i4jt*%=y&c%o#!U$QrAycxi-4N)znR{ux@rKbd$Z%br!43Z6~PaSDj|lp`%7<PwT18tStztk><79n%JtyeYm~-RtnTpT>4otsbj@3^QS@}i47rIzYapCYJc#4U%3L>A?=Eq5Ur)OB`QQiXs=pugC9e^71pVm86GgPE|r&{psS#ueW0FSvAUDc_5cM%f`Tf7g7SibQh|aL6!ZiXbPW`A8WeN@6tw++LP7t5s-bvm1o6+L3Q_eeQ1xC(qW7h!C6XqVT}EM)>+EB>1*&#dNweC=`VsVJBP*)i;CIJZ7M*ABWA;4Vk9fSO*Y&<0gZtfV@i3PuLFyS0i=F<HYVjWl=YPX$QQ+@t(E|VXM70<JyZ&9su4mF^DDG=eEq+6__#M?^3ts&@s>KFWi<PJr3sEhmqgsqcwdjRv(HzyH8mdJ;REs3277zY!m#VWJ3*L$&3a)1y+|Ms?L5EPY?@}u@>Y*8Elop}6S`BWy5uMj4dW(3-s)M+uj^Y@d05$#%$LbVGso%(_7}h|<%yJzh7cmg0QJPm9A^xgia7A>aX3#lmx?1k)PB{c^@{69Aae7&zp!X}I&5FM2F}|rg5oxQjRC9Qij^t6=fqR9teqN4L$93c)SC{3`DFdNXKK)y##6qY14A&RKb+{&f$ypiK%f0D5kETt~aC3PzjpBpUgKz!)$wM}bw=z`^&cOexpYiPc`!k+Av{oC^F&zqhvy@Zo5&lRYaC>;JsqkF8p$%XC%V#|E(4Mi<n!pNZY0IeX5ZROAw0_eg8mmh+fM5#`abzB=2G3Prc3KM=Z#b_-OG?9aSPPzM^|`fG<ATus0Sl)i8lVLlOa1jXYKR~#1@D?kOH+JJ0N;7Wzc2Ir8`LFe87c%nHT(biCx@s~abSxwL4Yk51o3~ur^BK9fd)~Z%7n0u;()Hfg)j3DuNc^7*FvZ-heFt<{et-aebxVgzN(v^V35HH%dIC+XWDB}`c>A(__wwW)N-gmIdvh#!YX;78$*(C2}HtJh=fiM33YV=rr>)}_DD&rJ%WFi#dov{pVvHmSQGJ1iQ~<(7uogWf2ceoL-?PIgsnQ9kLc{s)ILIHi(UdRJd#{SQqGb{T??0J`#^?RL75p64`t;Tg5UwfLn7p3Y2;(HmD3-rD0R1RreCQ$QoB1Bp;+KDr=n~0hVCFbpU?q%OY1lu&F9oKnRC)$E{$h?M(q%#O?V)E!852fucsP_)@u9`)iM=TlMm?=sYNxV4Mj+Qtj1(&E(>75)>02tfI)H$1Q|;|$W8iH?$aL-0mtPpx{2t1D^EFt+~qQIf$Pg|?kK-;A6d*p<y)SB7?~k0K}D5$rDWsZIl%i+)1GrfVJ;<!@yc|pl8f$1aXO9qwL|LBDrrp%q$hok$sI2<X_zdh0kVr?pwWBDQ|hUSkimse1wN-?+Lb2h1e&8uXr=B19bcd;`k3CDak#zDWi2~5w}L#vO7e0m&*!a@#6yl1K?|u9qP^d&fZVpMn#NLSbrX$2or+OUlLCnmO7XRXs@9S>+7cPm6U00cSroiA*CJV~Yms+bWjvO(w;q>fdQPfntmFahC(%ElH?KgzT;f0U0xw2sm;yyG2$|MNw{ugJjXL@ZSJru4TBq=b2$Q_fBssMeX9uZg({lWQX5a!!Tvl#DDIDV_vWGj!?>s<O^S7Agr81j$W2UdmXfYWmQzZiKrm9?&Qt}4MH;rV_4{;@*a6p@&Ty#dc7|8o|9Iw-9JRfHs2S)0lD2}?4E9xqoeFYe5DQ0m#{h{AMF%74onB^#_raIuwQkt1^h)*f78cx>wFJ&CKv$=m;3j5cEz@LZw>)_7Y9OXac65vpe9G#++P#hmXhm~OZm}39EDp70@aJ*B4u$=NJ2;Iz6gW$A0m4Y7|Uqsk$<5{$X=YmLn0`V>h{i3)7Z>2B!6xHEJ5PiuI&cRTw9lG0UQ;DH2G719b8(J*W>9EW~e&z(S(;3Y~>og5b)1(L_gNS;G@V`SP<t%-GU`r({D85WXX&B%?la_v*RQ7M7Jp5yb=P|@}{w<!0GSSC>#!dYIS4F8POldh2<>q8m7UiNYy`T>CfJV_xT1<Z;H80U4q-<L18I<-_<rG*ve-Mz@7eXNI8Nz0bq%lx7O>v2(z=!E%4~fk1A4_{wsbVOS2~ef3`gizu|1r<>-*SJPzBz^CG751aWOfE>$%$w%y`vw&3VXp0Pv|Nx?h?2lmWPIxphOTLsi{HmX8xYX^K@>-KX6%|&uMrurhWxpv5|IzyI1jXn#Wh^8-7Y7Bp&sbj9`ZnsC5zam2?IfPC&a9Q@$Iu?+Oi(7c@~5BR4bCD*cf5g2(^V&!D@%<aFAa%Rsy|1D6j6<^GDeKL?$?8P;Gk^|Il?@9hM?4bxpW`>%t*C0+{xQBev{YmK*>7`oro=3vCwz#u{fYBSUuQE%@YQ}7RFbHd@@acAIJ%LQRMy)8lLX0JN>iHNK_X1t?@BVdS6;HA@W1zCbXAW9H8WqrJDWx4~=lau<`(BSuW>d9yrfz7fY2%M%|5V{#fdb3QCB6=AM8XW@3z!0L<!z5+m#ax1-p=N?0${#{BZAAYv2WS>foi+%J_E``(Jtl@?f|F8=H~Qref)D;5O-vR)nWPLnk+8rSejV7tae>8rDKLeP28QsqKzCjhXv^~hU-G0t1b-d)l%oQbIU-P=O9#qwmOyFt0;TA5pbY&Ks6agepHjs@L#pU!qq)EWUujw3HmwaDr|l49#{+BVR$wXlfrT6%Sir^5)(kA;7J;?gJ+PgJ1y1qQz$0Glr=Y%8BKW<bpo@zL{-PA4jSaytOu%yLxgbEE<uQwcg8)^=1%cP}3*NhKyruTTEp=d(o&$aetk!mc^;#^jS>p$G%GJOT*&4VgKL+l}*uY!q?I)MEejaJ)SC^XpS5nFUM#}nIq@@1<5uHs+a1JTXpGZ-TmV!K5^1x1H<=-VOAD1M21J&y<ej>_Xc|Is<c&%jSnUWK{oR^zP0jQ#aOd(9e&(m;hIv$&a=gh@(7veR`@!H?;9y=v?57i`cRnp2|kRS<AJF-bZ{YZ*x6Dh6(q=e3w61G4}+Bqrf;!7o0OlrEu($Ec%wr-a6c57v<+b=)53$oSSm8<TB#`i>vc?q<gmsEf7Qs_A^rKJwSEz=XgO1D&}xSzGRgC2JC^b<EzOSmbT(~Z$^H%ODa?i$avR(7Au8&_7IyKM5*g+Y(rK~(KQbS;*LIz;YkGr5Cny{?(zlRY^p4`jcbl`XPcR>(S;D+^`3Op`t`PMXUgRHmMiTRKPrX)Sr=OQ|NGOA8#0k<v0z^2<EQC@UqY{J}n~{(U*gXC;=m%5`2ScX*WC=O}r|RbX>6$s;7yWB-yo^|#7%e}TO5$13~1G@jo|ll%2F+^?oN{c>8uFRGvT`LwD3f%f*Z=oCMruJqIE2|pYh7W^(5FYz+)l0XKI7lfCAz79nclMg-x+WF~ugrAY;`B{*EAMg=BAOGnW;YWU1e(P5i&#x;<{g#r-?<wj1G03wYCA<HJe1NOViL1<stIdV0&V#EjfKe2|Xi8&Ll`y(m7-d6@wk<~83!@)}S(uI4Sc_RXirKj@Uuq)E)_u&{QOw>t%;Id!=4i}nFU)RR9BGKzu7z2zgxN2RRVaehD1cSTgVo7}RmzFg%86C`0IQeX#gi;9yQIgerg9OI)U_7R_29Q|5I=Hb_)j;5kGPq<(aqy|ZXu6wKXW^`l&iXBOhI@lxjfL%OTjC>q<qy&AW1xtV(x`BK=k!M6b7Sl4x(}eqH_zPbU&i?1fuplqW2P__%fpTGNSqlqWdbM{1&b?4pILM(f>~V(s(%fz8u%=vQvx8Z(2i^YYSNjuQM0AYnHB;>CjozEOiJ4@pC~OD}cxH;yF3-+{}1Q8oV|M-b3|$#(N@b-ywUSA&cXX&9{)%SCQRUkmZ+=?U#}DmyrGE!2&112K&JZTfh!0z!G!77D3kN0rqGB7AXccNfOw}R|A`QWnew`3#{hy0Yp+@6%7b}zp%QyfK<95Q`{1Xc73I)`&4qf43gX)v2WY?iG9m=tu5cOT726I^F2!eXYhny>QVUmC6Wk>mQEW=Zmli(^<()^^J8J-BVBGuT`YDJStM;_jC>`Xq%$f}Hz_0CC9!k`sYLS{X^J4L4Y62?3xk-PFrDLAIww6j0R&@d*~;yaR#Pz<JJjRHnnE&ZI;pK0q@AXhp_*3aX-e6Sz`G9Vn?PPdMBdfLazWcd`gX_C42O$aEWbncuF`w5*b>NG%O%qxt-rIT@{RSD$@Y^>vEwqsd|Bx7$~xCT4!EIm!!1|MoFepPN{W=0x-bY_UL?n6P8si?hr<>I@%Q00p-mPfhnp+x2J%(+CGT@Zd96#x3+)omvZef;b>}Ho3<~=>9RrSA7CL1$=)85MKW!@AwT<+b#WLGFPUg~c7FU{!x&~asb>|jt0{3%^d79hC>)bg$;~r&B`;UDcCR<)wYc=Vlb)g3~mBqGla(lq(T^7#fA~}bf2Atwsz)hsdH8+GW;qp$qVtm*o=N<Nt*V$oSWXmD5Ci771!5yt3*SC+jjAi3YmVim0&}F@lIX!}z!gYn4tK&m=O88R0a7DF(OQ;{(CCz0^HH&rEOjZo8<T;%Cb7^8(q=nUxw$@EL+V|4SHpyVSB;ze0vk-8<xH6~-4dj&TE^%&xdTz01bKCHq=d`7J^uKscGlT~Czj977z)Y4`Dq2lxZe1kCrebRTkXd$L7P-vwt7{07nhKoKZa`PJ1k*lP+q*`Xo}${wCDYn=Un|%lEWxjs{z;m|ddMqlC|9kV?6qvN46#2!pGZfnU{>1zd&5QKH5b)1TvCg3d5z%eP`Y2}2yUgbA?4QcXg$Dl^fIs4$9z<MP(dPb_P%7X^itk3!<lB0{%B{QzYfQb;_<uctLS4*tCzK)9?(j<R=?2M+Db=g7wrJY8li)<xDL}aNY2+f49Pl3wrC9eX%`u(t#E-~NIk72<+LC;GOeUgf%dq=Pvr>Tlr<a+opM_Gfg>C9F)4>OGy2A{e1~uH5q`?+pnK*>3NU9*?ulo#l6w4wbmZzXlFQ3{E-72MD171if9yoE1*T=IT&2D8noekPx~@6s6{aMaR^;4T1ID)|OmGeEjs652pRYN1wI<^~FnxPK&ii0?_sBBzr|@d|n&(RtPml)OTktxm%#{W2gEpDeq*u~_u1gf1kp4K|6r6Wi<`3eLQf4m)MR_@Cs8@hyd8KKU_bKi1n$uaY7hU%zQk=Jh9(X&^#-jg>&W6RKJz;5SRag$16_%fdh83hJw6)PMhT|FWcmnU4|H_N??|VD_8{QKCnl}+`FF(#}=D)=I$H#dx;(SGM-ddDd`@ubb4HrEO;(ijm&^+3s>*%Z=#FX5iI3uJ%I<!UTI<o7mHKje)nO0dpnq@<2s12tmw6)PMhT|FWcmk{8zp^6!eM{%xFj!K(;os1Mew@OQ<Nf2~JQ;DmqBw8xwvxvPQ$s`PJk5d`T?J#h2k!7JXQk_0hT^zBJ>V{AN25O%$JgNTpyNA6v-lhh<qH&rwl@03a6BU(Pr!5G?MK4^cYzbF4^vzQZB{>y6Z$Xl{_%01j5uFWoVOO832m<9W>_6PAcNfuTH|t3WsQ_%Jf13ZIITft8_eNWhsWDC9Dn9=+O{m;1Yeebdde;LwcN7JR?_xZNiRxf0+VeIJ+sa943Aa8bE?qX;0~)RjD#`^xwd@KwStam#Isy=9^?vhd-py!vKRcBo#L9d0_`~Tqq)7+<bf!|GcBBdvxI!X;NCSL+0j<Dgwoo=Wsnt???EGr>?>Jm<7ADkKzkDX=Q7o$l!300v~ty@3MeJJYegU93LZ&j_dv=+6*X~JrJp+^)1Zu2xs6ani{wu?Szfrl8sD|hw62<d;PPrAmqbh0BQ0x3wVbU$I|=<RTFC0^2Uc9uTDZo?0H5n^sHdZ{S2sZ$Etc<ey7bj?(geccBWR#Z+KU75)UjxP*M4A|Av{FKaXX#HwRADqX(MOQBOFg}(sT9crlkd|7p0^2IqgG??X-!s!&aa@hW;Zu>XOoVmyd3_YV^Xj<oK>1XM$2J0d-i%ZRTiqkcWfi=euhR55kw-!*~=n^zVId_XYR89U8pnrO|v2qrLnd-Q{eYkjro`Zpa^VACBOe+?cm<bH2rmB>_i3Eq^T4IF~f%gwmDnh7x-q%}3iG{YKK9N=h{ld>#@>;6LVD{!QM7IGl;L5Bd#B5ZmFLjY{Htjd0%n<gw>Y$=84<W5we`+%E{kO;(f%H~~}wUZG29M-ah%Z#4>aAqtwTUl9Mk?=5K*WKoo?lKQ$)>Qj21=(cD<D`zEuX>N<_38b`gUhW_?$}R&lq`q4h1mdkN;1OwVU^EXz_z#pUL|hS=&jV>}5K^B{NPS7GQ4|OQMW+t1BDC-AWTmfZ2bG~6+!RyU6chOoSK~}vhn2siI~+yFxHoO$k+hg+&{SSdBY8K)@FnWRuc)=8q9#&|8shT5kQk~bBZJ^O@+rTN6cPqCnTA(lAx47iTSx>*K8mx-K#nid=&7uxD{_>M$wS(u$>?`2N*lBht%E<`puf--Jq?<Bhbo^H;Z>R5SZhvUgSn8+;ySj5d)R)SVHZ)&<M@%iluV8#0v2<mOCTe?)Jj3P1hAzZYBK43d#R`GfyKA0R@P2hN84$$ZI#W&BRPP~y2aA!IZLKb%(M9V$};IaE28JEite@gy2je*9LT3pHbA@BNUd)ZwTykM8Eu-9O;^$!T0v83e|5TAp6U&`V(-ZTgB7#JGTZvf2>Vt#*b@27HcKHpC`s)sl=~IlX*WO}x41LfiguaP*eQZZrv0{-7Ta7JWg{rsqUbZLMkO#CS@ks~(<8(>*Z)g9fwW8cH#JD&6gVX#g9z;rbwkqlclioJd9nY7J5v}Jr&RQga#C^`iBM{0Q>2WIlyK{Vh-`yv`3%%moR5RXj%a|7Yb>AFKlqj|;8!|c-qSvC5^bdsguqCxO39U|o))CWShaTApL*$Z8lx*{zHY_p?Wb5h1Rb@Xv*|X}>XqDFXK`O0#FMoNFVqitgA(ui=U%lN-B?}<|2WHy<cV%D4|RRHkL$vnTx)LYzTl>=3O8^cas+f@Eoc0R-R7#ck1N|EOxh4268I4P#9USH@+Z(pwRAa0=u~cilQz|k+!iP9q_w#Z1jA4*$rH6O&(gfSRCDo0&B^=G2ESZ(6UU$6@poEL!eF72!ege^j*=0ID4R}&Ctfc3P>2fZT`6pdrHFk9L;^$5UnB)>pX9UKlFON7bLl0c`%qH5D)7o*NEpWR4&!=)@!iBY&tkm$-I&k}JmTAb?@C(E{V6ToX&K@6!2GP09Z=bq+(>!uI%q;yOVhi2n#aY{;`XP0Wb3t}jnT>$i8haZr0<~PPG}xors;K*Cd86G*XnXf^T`fawS^Lp5fUdYC05G)y({T$*~J@W2aiMB9Q~4VoZpjJdMI&pSOT<CQ_xh+M+3AvMQdAXsH3QcE~D~#f=VDsi&!2iY>{ZkAVk+wdHa)UxOmhMoFDCK(E!(hrn-@|(#@sAZY@1@d-y$fnoGJrxw*T;<J<!>SHnGW&r$X2fQ1(XcWQN)HJO)KlX#^xzSmOO8zs-ZrE<$VAg8?BvNcR)QCPT)3o9rc!zxJ4u+Jn{Sfp@ROFk3UmY0S_aX+-5qMtD=lAeWqMu);G&|+w^kzwJ`WlA-@+f>9m0KK)85_zNicV0{XiC4<M>m~MYxXb=Ew-W6L|E_D|KXE1ecP=F*vS(0Hr!m@1RMUQhx|&EM?Q0}!XF6o9p(+}4Mi`1utv>fdyA=I1)>_y)OD_9bYT87&tsi9^+}0vHEnDpw99BxGloD9sCV%f<yHb+`XF!&@BeK+Olf`be%tzgy;bzHX_l*p9W2BcGB5hqisq1<nX1c<Sb(Hunn(w+O-U|iuBhU}1i+%wdPv|;Qoa>5u+>6$`el*Vwp$Uk-0d5L)c0W)nx0oW`8j5h+sHQtgpSa6Z-91G64l|XIBD~ZT>1Cx>UOwvV6{P`QS(@NgqIq6*TJP1Oqu%FG!u2?zSDy=b4Y@AR5BL%Ny*Pf?`&{CCwIqjEUCMctq^?(1+ImH$mzPh5ds$_&ms)0c2{F!h81F+_N*{!k5}Fv6lE@V!vUQNNL#e6NqH>lJOn8nG>P-K2==cAr{hM+O%r^?mSINI8;{SzerBI0PqnPLATvUbLP%8+^VYHHdrf=yeO8Og$#v@I*5q-hqD1vuTUA{*R<UMLC#VJZ6sRty(5Sc~a%4S+D=jadli_XK3ya@f#V-+p~T4||0c&v^Er_JTL;JdMUmHQg=SC*NZ!&f#$2-LF}j(}gSXIuD7yT)x?8250wc$BNkb09T0xv%+x`;L9LL~^>{QOyoQ>z<R<?wZ^V?a=U0o4Q9j4DGM(zMgk?EP=aj<y@?Fcc<(ZchK&*ZFa{-TNKdB7FlE4VP9CR)wE|;(Iv3rE`#N91ueb%$P&9x^{s25cOf88yY{-(b=IF<cb)8dX>ZpX=jx@^Tn{bmx@ZRXl_qel<)v$kFpZG2t{OyWY5BwDm$fb<f;5RNw1CXFIGJPTQ15ohJo`m{w#l;Ix}y$8$aO2IYVkBDEa>ODT3hOT?W|K>8D0a^e+H!Z&W(@{+;sWeEruWtegL>duDhKY4p|$-lrRY)+=~FJ%So>^LM9i&D21ePZ}?AlnSXVE@YfC+!HcFC#7zukv4(U5#9dh8Yf{+NIOvi+d=!Rrr}XDd@&$}(eqIBsx{fdKCSJ`ucmf~hXjs?k{0I`#aRSLm52Q4mgiqWey=a+yPqSnrO_IwrN*&Buej2RxXo&WukvfMa=uVohcW99%p$#x*hbX6X=l?_?=F)vk6}4$#n<ffem94%fF@6Cl={MrH{z%^C|Hf1N2i%Tw^2gMQGt!Un7B?Y(^TB5Iq655>cFOy-O`_5MK?k6u&T137tBaWRK4-8(T;4i!8(YGYgL}=o)cneQBE?)E>Fs{R`W@6n?y)xYQewSlX-PL!Q@XbBPu1kK%ORT_VNK7<c&ue#8z|9MTN+zxsiPOAs?L(~+CWNaVks_Lq?kmbO(msxuaxHjQk6?d9XRX8^gFI@r1XVK9FKXJ@4u5x{wX=_uaIZ{1WoC8){=gNHuXzU?$C5lRA3uLp*z8kpp|}SI_^)PNB#<U!&98if5#;;9iJj$zl0!-rr$9UuXqrb;*mUn$MasEB&m3^M5Eop<25ml)CN2V@}rkt<Y-Hc^s5ba9>^u_7tRJ5me3JBayjTY{K-n!7MwVgqTDPv|CF@RJ?1d@lh53bJlXZ(Lzq5usil}*l@^e5qrmDvTOrx4_a#;r$wR1xx0*~<{!mY%(Y`Nl5o!;)mt5q0vWsrYV){`=P%CK`+`8C*AdF?+kL8|#Wv}HIV9)nxW8f;~v4TwRnLshlu#_emt#jpwG}JB99rL^yIHOx=q8y?88qHI|iTPn^C%Q-!oT$(qwcUY+7Nv7t<UjYQJ>*Oeq0(FkAsK!K;DT-iA<5`m2+#2|5Za@5U+|8D;eHva>9?hx{<k#E-$`ry7qpM^(>aQwtF(}A&>gw~jV~dT5XOIR=^+0_Gr*|r;Tp>DVM@ZAP~Ly?H}W`t3U~E8afDxk3;DUQxM6fHaGTZ#_S5LVuNYB8@Wb5BvP`Z85!%CKHWdh7O=g^LJ}sfWw1)1|Zca#-z~XP<VA8`1egrGn8dh)&+F#H=jN|u^#|A6-KCED7Six+tf|+3j--i`6SiF0%dWT{8et}*d0}B|utK3Iu)BBH6BZMwdIPIpAIA0^2w?7pGkB~_cc)>X2aqPeCQ#)CxIV@{Kxk-^w$jvkj)Nujot`)!%5%it5przUoo~Ij~)IM|r%K4QJ=43jYbL%Ls0-N1hC-N|z%!~C~J`4f-BJ}N|X~??iGDv60YT%B}(2P1AOgc>m>-V}`r|NnA7BMo}a_K~?spG68+{#!TZi{rVZPosEM*G-3?Pl+^qf4YM+y@%r%4r2xM+-PyCpey554q`LWFJJuGPK{I-`91J)~>nKado7;`$!78T#_AppUHelXAk6k@O^UIA&HR;@oj>5NC*W_kmcoo8NWr+z0no?T8F?#MDR<^#4qIzu$o`VAbu@%_>E-cxBP+wd{~GVi}Eno>(&yVt4LzbEy+0<R_c|c1CwV03umWYQizsHdHN0<GgMkrckoL)`G%UwGK!>+WgnElASi;e{zEXS&)c8^#!z8yfcl=B`jL-SJWrSDH%?2lQT<0Dw0iMvik6bpQYK&x?@&vv47oc4&gL#$SW%j7G4z}LM(6D*`Ka8vQMVenK|IFI=WT8azjY_2th+9Q+<na8BTbGf{e`=(-?@`|)NQdaH{VLTK^Em2*f%bht+%Ik)_%jkF)qFpb>XPRIdz6BsFht|x#J4T1ea4vx^NhS_&nR5awCvcS_tgR_6;q8C+ugXsjh`lVLeLk>vz7dU-%C-d1#;9$-#Yc(-HwOQaA`#m|kNDud#Stae2#vpcvZ~LU5m4yrd;3frOnJgj+}_+<H#xcJrt11dnvFyu;lPa`!OGhY}Oo7U=<E=8l$gSG1Qqfw$bQm)x(G&`q^suAfD^Cf3iDv8gV#{bG-7i|w`pHr<X}w4JgN@Zs;-QGICp^q~ErOKi1{u>~4!-{`0IwdS|hn$)VvBg-yF^qu^oM`eu8kv1BI%9CGGgX}%46T&(>7X*eeI)vbDGRE@~{+)00J;^MoB|<970Mw`jGFf)XI=L+8<S$TlJk6|Ww5oofowN|LsDy6SvKpu5EUlKcN?OvQwFumPUR$YI?3kvs2kN<a@|VjjS6wkV<f?~$J2e~nXo%}1ZCp>O>iR;A_mg<AdG}o}KH<7T-?irjt{G2o5!}~R<|tPL(UY00yM$cY{^A05k+a)24z~rI(uPx!;Bu^|;N3@_xQ+aw+sobDNhpX*{J`CmJT6Y!VHxIQ8Lnd)vOpq!>8|P|cUHH%{rbrLX6f8Q``Asimadl#bdfd<OYw_KXTRHX+iOSd2qfY$>xZ8r?Vy#hU6#Q%8)Kk1ZN46|$-2%4=v<VKaaKoTteCd9G#aTdwWgld3c3oDHC7AiMoivK4Y#D4#EMD48p?g^Bj@Z}*>1ne65A;gAtJiL6W6uph(nUZE*{@<iFk`k!c#B-&Ee?_+Y2_kj`TW2YiuP=g0Jd=Adj%JR5Elgr8AU7XCug)`%g84e^*XH>W@aE*Y>YVa{o4;gjD*@f5G)Z<nL25Nd3$-k&4hn?#J<fMBIqq<C2^X|7WKF7ozL@5lYl&w2oWQeC|n;VFHHm0_w?IU<}S99bOXLKZ-;tP<m6egVCQytz|29l#9r!=Ma2JXqslHWm<x^!y#YL2J~E8@_YIff2iHKuJ(fR=*_dx?m+*xekBRDh2+yOq=r^SI2V<Hnpvi5d|4`wWV4)-gR()+$~3tuz2r7R_rBzn2Ye?8`1uS#1#KrSHChI17n!ZSWrGfuqdHD*qBy+PCGh>5HJu)X+`g$Fs;{LH&gHGRR<e3p*?OY=RzJo{m$rlYq218j_7*b#Jxv1H7l0Fug9JS5zL4#p{v|G2Cc$6!aJ{7gLc0V)I~_vXcfI+B>jq8q6|Z+KdA_TU@cxARyVBgj<>n?XRp@Wzs@Od)V<)(X{l@w22hME+X$4R;SS^#faFEoE5MpFU5Imadh45B(xkqp~fFy7s@MsHxV(_{cQrRI1WQSd5PZChEV9s<2?lWma?FhFHLPzolox@9X4Ij~6D5fVRvtGu`-<Dn)C-e1z+(5eL2<;zy9wqgF9@h1ku{oAchgyAYY5nyho2992gT&ck*<x29h~uOYe0vsq&bRCtFS9uAVOJow4}(BA&=s3S>#RRbwEFaw<)cqEK!x-mrO~P6w6XtOGx~9I@!z%<y)NkyzgG~yKO%nHB7Sore(z8gT1>@gF=96}kd+&7PA<*`I5ig!${qTXYtcS#OslyA&E<iJ^lxbpFQpzZ2GM*O@%xq<OM1j@ImB-Zij*NRw!!-y{!U%w3=NQnG*OLy)YP<5b3u|6rzcvGQ)o>tq4l__M)D{a+;!TNZ-qVwi<HV*PdaH$`A#b#>PpBt%_Yx4p~=+Kobp)9$ay>({58x%Z6l+!qeN*}*oE$rMZ0nUSrMx(c#GEMd0K&o!$wDIa;_s!C@zT5zPN~sAy5iEC9RH^aylQOzD7pt4q2s#<r2szfnLy38mnE={-me$jP5t5o2_u@FATl`ZS}Ib+5lChsGS2X1xZq5gG(->T)5PCStPT|1`5i;OI<n;YZCs*0-VV1(j_|z`dLNeY!bD%_Ef{lQvpjxsr3?>F2>Sz^6zOOEZqYv-2!NgrjYO%U`zg_<oq+`g&nEE!Ch@L(oA|q2k9I<+ZGVbVl2@2yqm_#d(bScXfPb)5Q(E<ngJwIlg4QbeWO3o3_U{g^(FmcncyC)&@NoXNgGSoY#IG!2RO{`aJX|^2-TySE5%LS=iJA&<8NF)_}>Y9z|G-1?pKNLHls}Jm0Iou3jRfz>aNLVcLy_ZUlY5BS^@%~4cc#AobGbB^`-mM^0{-?${n_uZo8dwYfz<^S!3V}6o*=N(JI+vE9pGT>(W>TmpimG(mPjG@3{y)>ze2e*H(XZo%DOxLkGA%c>lgy!}ZflP?IlQcR3C!S>YN(S$-<LTybgYGD>yFuv1qghi#NJHc1j$3o*;j@AMfI<9evMGYH;C)JVgqiKeI4T97(HPxsY2G+LX|OpT`H+JpA!*K`d!T6HYv)JgoAPT_v~9WRB3zO3I#3Y{XAbdq$|vGTnRmreRLLbV5iH(HZuQ_ZGzv?$72Wt6l!njVENOq&blNX~$8x1e2w{x=Bhfm%m8YGr8(>aL^NkP=CxH0)AgIWKu+lVq3gC6jcP^ioOENeW5Jmn9u9mGs<CGVy1UopVYaR>-nzQkwQiWm*m$I}-(Fv~;AtGLSk!%eIz9C^lQ*I7$S0Exz5dGr=!|@){ybWE(ke5c&wg0)X>wh4$B-tTaeBXt-X}6qZQiSz&o&^*~)c<-ARi-6+W`Y`09ai!#6-!o>Pg$t9AkE)}$02EORB@>=A^c;v>HE-mMCiQ#nK(iyu+EA0SHKooYek@UGWr4m*cW!Xnr-tPx=qW?rc_wQ;F<i?(m{=OmQ{JZS?Pk5&v;0bVlO(+W&q!R4W=kzCaqU|(+7ST$YOlLq`1mem^9boLEc|3i^Ymr44skabvB`ZykN;DfJwo(RQ&Zf~7SwU}PH>Z{JTnc`yvAp3S8V^*Tf=_8UFV`GARtte%%5hEolnd#XoJu>8uLJ3>PNB2<Gws!_Aii_7LZ8wiOG@)V)<0Mcnq|?@`_t$r+ksLQM_b){P{Tz*PxUxHN?sl}4yEl!j&U1!k=w^--5Hp{tBB>hGTc3oJ;<$ikY!aN%LYM~t#xPgrrT#J-3I%}{fHbJXTx1LoA2t`Mpx7hyZ7vp#n~O(0i8U}o<Jc#wi<Td@?qJN+9iEzC-j`{)~&V<9QUJ6u?afRdTR%3qF-7CDCTU?tO5;tNpsN0+S%G_CmW|7Z8;S65p4_a*W5XcgwKe8$N0pR*Yd8G7IBR<hik2=Tn9B|=o1wASQPm^DDo@O&O(1Qj`x8NjDp6Ebd998t0k3Pc_{;r0^cI}os(R4PqNz)l*Hwd*~Y;iwnh6f`WYp=1|*kWmHfI_is~vUqqC7S6Qs5dl1Q+86eLj}Z3%{NEVHzstb{b$gEA9~_K7xBluS*fEm5Su(jwYZ%j+QhL?>v3&PJB5(&nKp?5`q^0~l{cjQeBEz*L@%?B5R-c%l<gy2eOJ9VYd)zjV=VG7<u626A}`iq!@bt(_=ihcyMn*IT&&;dM#&z#}Y0`wjYialDNjh7{W=6(G)v$P)QLW=Ob<l=q|yG)R3hDair2k~jQ>U-5o^$+OXRL;n*v+iYSi&?wiy{`(}HR>=p5<|2sdiZoE_!oju;-U0yb^Ba`xWhmKuz<O8FzM;nY9^7ayxY5$oT|cFP8c7qh9nIEmv`YKaJ{<<;8^fX#IUC0N3C7)xN(Ia4$FdO%IS&gt#`Th(uCugsZD8gbNd;F!inx-J(`AzkE}^6Z86>u&5@yRpY#962kl$G@82D$P;;rn1Iz?Mcn3k2qnnqH}OUWP?B`2n&h^)Z0%$7PbQCiAS=_xTXM!Ly7=_DJaqnto{7kyu1^gS7>*+aJjpRE;Sh1SB<H;{{<)|VOu9nlH)tGl+=UOGwpz>LM{Gwox!P|zD{cN>PqU8Yg6jm_<$HgE~GmdmCUP=<=Q8k!x!{2s>VW1M#}-V?4b4bkb+916Lb)|C&nfMilnl1Z#MSp|VPf?rBQelA(CTya>YO%k8SVG&z^pi4;wP9cryF_z_o%%%;pljh3<nxyGyu-2g7C^%hpHFefF>T0>DkF}s-HkH1$y|mc=qHQiSU3S%&T{P!(qdCI;#Dm;sUgZwM(#L{wZ%cEKMbN{=p(uaou4{L9T9?B{-*SuL-$q$=*V4MV681fc?s_=2<MyrHwz~G(5<5?~xg^@fCDXJnsoZjjVMG(iNF-w<NWFl)KpB0=7wkH(fjypJ2RYh)=W6yVe_*p9BgW7j>qUof)vG{x)2#>%wzSj%gx)}}Q5D@yMRhS{*HI8Z?I@vECeqCQ3wh%|g7>;Bzd-y9gLaJs+2`}G^E>|*AN23>bP#?U|1}pNN6#raZKh1L8OpU7P?nQ$WqQH2p<Nr%A#OvPxH~Q3AvA-h&^Z1HW#BjXuR|yU*QgD@p=OeTzLfk(gz89$ZqTqZs5#1Fd$~frBtWCE8b9cVv=-j$xPD1bp)k{G3|H1+++D}>BK?-H=rqYlrR7=h4jY>_KmDO~X}|V@S^FL@Si{NmAnL;<n6=v+qj5Y3?RNC9;<&G?1;Sl&YcH@@T`8gY(S}KGxglv}7yGi9ugWCeE(3Xv^ayPlTNiC1^pnXXdMb<Qg6yLGas%fL3tj=ur$1;f?WenRffLeG&c(?>H=&K-y4;v!xH->3yB+<jIPP;UNy7;xH{F$@v{y<X42x2K^czVUD#<>D^HrFJ?fzq)<KN^M{~FgtTL}GRB=nTR=>nC+`5NK8{i)3V9upBx#r(?D*6&P{{8_ZxKS)RX09~h|^bFGA9sL49@Q8`4O9mi4Cx;WiAjxR4c+{I;Q8m6p>G(8U(^h{MFY<rjv3_sv;Me6Eej(1`C#83RM|3=JoE8Mu{rf(>CnR2IpWedm0#&4Q;Nx@h%w0gG|K~ovk}UYiIG&Op;yr(8=iW1TAt28}`wjowKD{UCob3o62Jk+?_v6AK(BMA3D}vuys!#JdlJ;_Iy34&dAy2?kFU67`#L_;1WJ$@*r8L?m93cbvW0{GiUW29Hg{3}<r9OeBK8mH@g{59YC1oasL;i>~@gGZR<X=iG^#d&RK`ixBgun!ZLNA0wYifk^_NOK^+%2Q+ZZiekelF=waaVVle|9(dvWt`V-9xDX_8AEl+6HUz!d=na?j(41mkx2O^k+9y54pj5-?g@QuCirvS?oi5V->(dHEoeaSRborRnfk0HT9-d)Qwg|CtDW%$`WWbeWV}gG05oU5~ri(gf@eW{!o^w$SgS|ljJ*;&qx_8kqmbpgk0vwau59c5@NxV>Y7SgpfLAFfgTIdJqtp7sSZHFo`$NiMh@w5IjN83oTZS9R$OAOG1`IX&y|z5MGo6}*#)1z2?F<5msRGvVlv59l>zPxiFPfe9z;z!*Hf~iKE`(gIL-~^V`w+PO3ib<c#P}By<8h^<s!k}HMycI$3<N}&gIf@1}B`-?!h!3XV2C#LoNm^hK2*deR`>az2uknQYwRpTj3%GqrlF#+p+;(=a`+6JGM`J+X$7uL_e_UTHHoxCF`cOq39Y|HEm*rw1uUH?(wyS-i8J`uJv_`*3>2Xu}*{18>yMJH@t9rc?xrWK_g_V){q4-=EJqTv_YY+go(?fW%-Sk=W|+#H)su>p%MHwOnobD&o#6+7txWNQKxYtT|)143q983bW3m36%>MthLp2HXsgi`YeF}z8$GZQ^vb4V&`UTKEJ!Zf$7SslN7xk<nA<!QMQ64><Bj%$&tghm(j&V<hiw;>^g{aHhS3mfhJsm=+Cp(RMX715YtfE|vuj2jwIrNfO1R{wghfQrT~8<F2av}|P9;6Lj9@vW5l@iMQLJlnoYa8VstINGIfO?e2$43>Yduw=@N&ryn2+_CpOf%=PoWl5LM@im9okHf>S#T$YxOdG(w~-8FI!1HYt8f^B*rFNs0(eEj<+k&(J!$gFZF;s5d__E&*_nuir#s}II$POnY|8N)Emy9dNa9=w}J<I+j)+6od58y@SomYao$tO<Gqpy@16AX0<zG1BXQm%E#O_&PTn3};w{!|-VjUY)w9}OCL8D;+5)%9cDkW<#Z|KxE}n~Tdt53T<}zA&2fyVqq41~C5iYUTw1B>Ecjby5mtSn1d~H+ZOY0}4t%;<!k09bQ@(q2%hx9bB(-k~lNAV<W%7e8i_kdSwFBc(oe&sJg(G8>y*M~n1-dwsRkK(SNsS)&==g|h<Mt%7vRRH-WlDz&ysqUYYHvT3V>MxM_{sh_X_m%5@lzM(c&F$CFT7Eh0<`>avejeT8XV)8kCQIz6w_<*{b@MaWFMf8r?H6!a{Bo|5U&l@I+qvETQ1{xO?-lVYyC;4Iw<7S`bqri`xdOZGT40UM3M{nxfA2<oDe!|X56soUfuFQqV43C$td)0xKjcK<pezYokRgFM`7#iYVtxuq?&snAenmduH{qZC7#{6U<7j^a*Y?kG5&sRRql~Oni5^gUI!}{mAN@uf=^8ELBs7mp(KK#LlORsUVird6!@qYU{tOZNHBFMGG)>OZJT+RTh2SM4Lu&lI{z4D*B&)vWbe4&WSS7A)ZIB-$c(g6#CAO0f*q{8s-pYF}rIc`aqzN3=Fc%@qKuo7yS7rCL=69pu*e2;{_r3n+X6aow$1=FN*2DdPnE2MEa>HB;*V!$0_1r!8p_kVs^x9giH^R1g3v7Y6)rNcLt*!UOs)oh09AV+6Vfpn+SXtd1RztrJ`$D^hHPsqnZ8dAySMn;XlN<@_EDORqN{g^Ik~ORm-wdnHzlIg&eqpH)<Ig#xcZ{BUi|M%6msWe9&@?Y44RPnGoBM&<y2jMhrKZNn`NmYiD<+i8e?$btP&CEBOrFxQ?v&d?F<#9ONGFF7W7#N17xNPC%}eMt#qhEa@E|XiY|!u7WU@7-irx;TY81SgT5~)hQxG_7^AJwyDR;_JyOZ{XJ7N>vUS!c0`^&9#S=~JMshfzIiow4v+)`J?ZFf1{Y3I2cb`?3d$vwBp?xnSMFAVW#Iov&zyelYuC-j8dp_|-t{mD(&$!?GifM4$9s%kTr9bTHWs-1=R{#A?FU@d4HG&j6<X87!suDW`zt2}q#%XPO=j=1x(-aVHeyd*N%%O<V8qEgwbAX&W{9PsM!S@6jU?=$Y}Rp;tnX-?<mqK95G+UuUtPwp5>`4VdHzNR|vQ!3-$quh3q(%D2xYE>vqpOI+rE}Pk8F5Gao&<(HJ!AeEz_u5&1gP}U31N5nmwnX}!Wz_{%OxIdf-D_WHtToqX*4`3Z7t3Wmtcvxt)@X;KKhL6Vv$ZhHs@=0{=35Du+_FOoByk1xxhtdRT@~HzYUvDDPkXwCTHAf8*<53k+s47G!NL{<nt<0w(EwdR!}Ju5(-)`(sc3-}rq!??yR131R5#R$A)LS_!lF#)$~KqV+D|+N8M6ZI8T8-Sbje^7rK}B+hSp8GSu+`9pU505B&#g=cW2M#h@O=55FOWal-xmOysri2fy{+<tK>Chn(3bN5-6Z<?gW42e&@t)0sZMl(FWI^zH!y4tIJAoSX9c6P*$6Z>Fw<MR@#4R?BCVh{tX@JU(<&Eb<GO}=EDh{gd<u4XEcOJA}Jxnd1_E)4vwRuyq~J@&(x4d!_h?35UvHMgCTP&I!pl=fLk0!$2bRVfiGGHKQt4hJ07nX1P|1cpU_v3_^st*YAR9CfZtF9`JL*^9eA|&sgdHiMx$^}p|5l!_0%gg$UGWvd1$89q-EBLw%7zZX1~%cJBVU@hf@WA*XA;DEmxAGT^%0n+CmTZ<^67aXlKe~?pG=5HcO=2D?{7~S>i6rNp}sN`i|y>OKs>L>PYuU_qzv{)ZIp^U9ws3sNHZ|Tp<wA05{$pLZTfqa<zd<R=^dvhAx*4a;Z_;%y!!&yJ6=X*;bd<esTqEl&fg%T?E{2b0l6gUe#64xn8=$_11o_ht_Z%HN9&tPuyp6z?GE6F1?Hbb#}1RQrDKsM<{uDttv`hLP@UsB|gf%X=xF;BPP=%zSNTBkp1a-kK~2F{|LpdF6WdE^j1dEY50<La*$@olhB9p-Sksx3vb_4S3#PbrY8D|T39-YvQm&O4XD3$r?EDkX4y})+%_Y0kI^N&0a5gVQ@b#z>{R@v%f^FUL2y}R?~(kS1$lwi)K90;5Zy-;^f}G8jI_oog}yi%XM;JZ&EyiclH1r0o@OWbm|d1+c1!A6ocv%9B+lZrwB6ESc3Jn>33Im7KC+d_(wR2fhG1&j*d6d!yr5J^ZWh;lu9{AFb+xsN#Pa<kC;w~yYzj<*0odw}>jQV#!reZr=C)f`x6x*}6}HX&WH;S3m(Y!I`CVW4nQQMlx%yc0if)O^=XSaG-DP_V4!!Cnwmn`}TjCY7ab7j+=ryofUK`8nb+ve2e`ucJ`nxw?r+QPgqxZd5_NHqZZw9o{bos;kUcU9dk!WwcRPcsNI<G%J^Sbg8uQf08>hox?Dz}IJ`ozo1dA-D(1e)xryF};QPTJ~zrk~w7n&LXqKv$bOxcu~`OF*C6O)6(wsgO;l9M*-xttzFka7v^Pz@2}P>O^8~8r<vGOB>wl_rI7T7u=a;w)G6{RGre*#DoIc(Q*c1d2K}ylGAdAa09dh&}f%42yX6H1QFWn_t)TFzyH-~rUZdgBnSehm>&dAks%12Vqp+CMTQV=$owD>U*kgv?)7_$X`&m9T<U3sTsv#*8rX1G#g@3jcF3i-d(NDPe>2(<SHxE0kx8zeb#N`LDl#wwGVn1na0fDQtm_F!*ik=lE#$SUBgb4Rh?I;n)&kPW&dC?HT*||B<+B=~<|N3#!^psq$iOoHmVxmg(UXgZ4BUkb93y4<3yI(y5>2mV1f7zfXszr;20lavrbPx;Lk7km1Aj#Zo<Ros$iN)b4uzt#b)>$b?_4jZsdk7K+aalFX+zlP6$ygAc9*H48%w2J3Cd{KD85bfUxLBo^g7skJlMM_*t?K_Qx)ue2JHO{*n1e*yD`|iIM_QmW#{`~?*k$BZV+PcuV^sXdpg*A71$eWO1Ht@4(y!`>|GJ;-3shI4D7uK?0o?2{TS?>8th#j?A;FRJ^5eQI~CZw0!H{1*!x?s_hzv7Rj_v$*gGHCyEfRn3)p)y*n0)o8`T1CGZpxyu*(AWF3n%L2(WiMuy=nx;3n{WH%F4Y<x(8%-5BgW4D9_2*!zsTrV92h1omzU_8t%Rjs<(?1AF%cd+&8eAtblB)?n{dZoEgXvqwf$J#1p|n}7cmSNsDZMhPkodlH0eY(+vi74{D__PPf_F=0hQAo~Ym>`4$3iv)=cv19WPf_n{bVM_GhJMF)`tVZz5qow@lzzjdyAMVEikNrmeYriOk`6($);0+ZB+@|V*^VBYIoW=%@(EPwr+7LKN2Lk6PHgJ{h2jb{W;1$R7<MDfbS`POMa5ldh=kZ%}L4Oz*^_Or7{{)vLf-fk{rT*oz`i0O~HU~kuWuyN<*7zG_sXttP@EgcDKcDpWJ!u-aE)@d1C39dIzX^QD#{xt6$3Qpk5@^dM15M~{pdoDz)TeI(4XAw}lFA2~)BAyT{=Gm~e`}z>|6On|VeeURhu;6*!jy4ou^=%a{B!%<#_qCftb25#H}~Hc#+5?+&y`dEVODFpxxu@u{Pz}Pw8aI%Jze)8LVF2c2wrJ@{8%3^O&J7UT0ewSvITNIN>Y0%-Klu}LTDVeIS7i0*DnNe|3HjaDhP|SXu6;s=>pHiiEyRTG=$(@!gYds2}cIElEP`y27%K=hHy&qgHKoS8U%P_dlteeFAzdwuY3^ym;hdAC3qp;vULc-y@X!|_Y&?09{QP@=}GX?Tk39EX&B1(OlwK&Z2+CI@9CZW!ntfKH?*TX!D4wY%65E|?ArEJrrR^QV^6h|JwWNcrTZ<`64+75?5)<%ezB$Yy`8oJ_SRa0nJc-HmeqZxZ(Vae3Euq~3aB4=xE9*1t|K_OxtwyfWwk3I-@0(=W3Q!|os>`PXDMzm@_|*7v=&d2>RySbLq)Yzh=)~XfQLVmq>@0=@_zY%CrWXSlutOfG^2p@p|kQWt(Vm_Q%=z^c}?9lE5=)kn$aNb2iB|w*31OW`xLCX53D%{tl1k;Q-=~rUP>h%So0bc;q6qJ=Ychc&{y0VtXT~vIv=g%_viq;-7UJtMu#~oZQ=^Fgj+xn52bOK_JL5#Jz%lFl2p`6KKd8d-28uG%~pT2W)Hna11%nn18dH(&uEEtrA=VX!(h#8V9nQH&G-HXdv6^k)%9(QPFvMjfZz@Z*0{U7gkZrf1h<9|w1WkACj@O=0t5>V!QEYgL*p9K1PQ7A#;#v-?m73Kd;fgzefON?8(F<}RrOvn=a^$ux@v(nbAmOif;HQKHHUyT7lJkSf;FSTnqgqg9AM2lV9mZ@&G}%>Bhb7tV9g9*&CkJ_{lJ<(qP^sv8Q9cvxx3cTU9&;%oGpb+I_7rROSi@)cJp09n9TaFzw7BbxGAnKu9k2|VM3!_Ecd~l1`^w;K)9_7l&~p*8rD6~%xVWZS*}1IiyasOX*3qnXsUi6n4w()bG2Mxo+b;-mq&qlvLi58CI@Cn`@mEw9T+Rg0z>#kpbsAnbmFCfW;`@dgTI1xEEmYip9T`Kxj*TFyGzI15nAU~(+oG61|u~)yL!~n6`+c+kp=7pWwN7`40<*WqM59L_r`L0FHPWgE}}~Q=tWcQfC=UJ-!j2^;02Z<9ICN}+iz3cW~jww_8be40!p#8YvEeDGO!2f+zfl~R@r$h*h+ZxLGbEz+!_1Cozj=?u<ms`bh=xm5$*@A>;@v_TPnFya@!@B1NKaQvOO}xCc^-<kbV{}-SxS2(e=^^<kcxeUXw!zIbnFfgg{=2)|&EAJIM=JgSQ%`PB&^|J*JuUrWVuRw6?K!umn29QfU<2@eT{uYnD@kmdie|oK_LOxUGF^!!4C9v;?-(1g`&;z0_MSpvPS*-Q;rWJXc&txXRku)rJdhh?3h>6aKBb>-bDER(m0jDno^&^d8DH@2TwdUdc@Fy>us)>J(oxQz~H!=NnX%cThE+Lrr-Ab>lB-I9H%K98McK0iB{Z@Q%0P9go91ZiRPTj!c`u!)XjJr-7kw_x+dpXbttz{Qsan{wwCuT$vr1E_DN=B`$L3NT4N;2~^<PuoEeeFZbMO+T`ZbSl5Nxxq?*5-cY!0qK~b+7qqO%iwfRFYvt{-q24N6?nT)dZ>o9TSXaOs=_0)0ZoZG;L^l+u7o6n6gVXG<;B31PTx_d@YixAz7i%9pX_bSwEo<<N#r6{FGcTu}^{VSuuZu45ChHh)%YWA$svB4;RME=F73(CYk@fp+qx@_aBnsMbn2Rs%T)32XWh7+)6+f^(1hPX!dWHAtVUE@<7|3!-r!%Fnj+N><K$_{-(n(uOFRdmcG`mdE0ET#7=72Be{0I5-zhk=%!0!myJYc(a?jXGJb_DJ!d*f!g3=THSb#d)n9XHhFcXM1KIOpeX7ligvivrX2z$+`FP3KPNdv`!DyKTA!j5o{8(m`&7wsl>x=wE12`1edMsU`x;s2!0%EJ_~R*K#ZL9$ym82vpLf+E!EQP))D%G^=ja{CZl;=zXoJ@3p1H)1H=E$AHZihQ8dmgkH9C`UWA8+$vi!v`wuXf}w=Xv;wvXEO*LM+XIVde_?DN>wT9|PrLlO)s+FeRnwua4#w9|EB(9o_`dLuO5H?JRF$H51*Ziv^I*=)O}R7|<(izFThcr3MK^dH9YCF51BEb$Z_`*&>MvQTyL?U^pd`MMMc}G4)J)#M^QEGeS_1B<3HYfuVqy{v(B(8*f1w}rG%eFxv<2q<n7*f5ru2u!=J@szav^@`bKp%ZE_by64>96t`i__A3*Mm72#QO5S`YCx-N27@F2DA_TteGQJgp$fHLZLqF_KG?NE^N>J$Q`_<smW+(YlNa$#zaEr|GRcpj+bM&M9fD7N!;2faYpnnx=DUyzZw_7}ZEi4JllQCfP8WV;kV*ZqaTRhkkW=>8-2Bsa#Jk=O)9$t>9U1Hy?LrgxyUk?jA}X_guEPm&mslTG~C<Aud`EyI(CKf~}F;X^Y%X2&WnL+-h1kpuP35W;WewWBbb4Im?Sj(!$$^xil!KdGw+ytJ_>nosBJvbZxahayz&CMxE;|S6m<2h<2LmDLviS($IC1lCHI6a!uqTSBu}d3jDwo;>#`zJZ3W9<CM4B3;x-D<u$gCSKA7-Q+b^Y<c-#ew_79LYgPCdWb{SL#&;|Y|7HornIQ$=NJ)JnE%b&A*R!%t56ErZqI-0({;uFQZEc@xUF)f(ZH8vEEeQMz@*Z4v)0yl=`CsI+%3xOz?zW5+a+M{n`;2e88obt3=SWwcE4#vQ$eHPpOF+9V26gNL^+Ek=WFx7RHKxp#g+A67AcqYe?g(|0+q)<Cyt^_7Z9VUi#PxpTeclJ|M{zhm%<sd{dCW2XdCc%LK%^A&;cC!)AJ&qR`+&Q+>BCyOMm}5(-QfcscW4OydCc$q^Oy|@Q#phS`Y$w-kv^omjFQ|kj$g`D-Yj!@nEc4~Weew&qa0gq&|~?7PV2{rxqP%#>mdvJK~F5DA$oxZpmO^k2O3}<XoyXrv9^VNu&cDp-qSXhl+L)E^u(3rIH=mW-B;YuMeuOfhqt(a{F@shx!q9d4!UY)2ST_II1xg#Kztw4ED%rP1RVe3-f<uIh>N)M^q1RCN8DVR<G!Vyt}fMe8L1GoWE#YKn0*5cnZtXk*P(SrL-Q2E3O|J2S>U~umJ|y*Ck?-(!n}v-@l5K?y}=!gpk_)laW*c_DfwIeh<9^9;<3TuH3$@9N)V`vVbz6!y#NEd5Y}Tu=<MZYUQ7rV{BPq5{e>~uTG#U+R~6Hl9>N7`80&+79`hMky;CR>1FVeZz^}-LUoi+Te;&dGSsy|(NrYdKhYwkI+-y8<dx1BFy@fli9KwazNkVAmyH;xCk1maDk}^C9@lhlMqRb&g(slIPVXRZ})Hoqrke4Ae^S_Q$BXo<6MSDGje@>Wg=5nFGLn}Hs(m;U_NUMhsss8^|YwR}p=P{#90g;#qAe|`U-_2%Q2+af|)i#>Zd;^>|gbVIS2+dq|Jhn=rLZ1ig6@q^r^CjQ;*YMv20IeNDw14nn5s)DOUOF^{s*;FCJM+O!+;|_M^O%n?#qz)LQH%I+bEK6Iuag$>5q!lII*-}^ASGS*KS=47m-zp79<%>yITA=BNARr4KD<uc&WD>rlYRV;^O#TgtEJ0bLjOEwyUUAFCQhN|KmYgVF<<?6=P_UX=RD@cfp)SK1S9sG#s}KbS1ylGN9*99CP9&oLLd!<FjDSNOE}TeP%EEemE%fj==S*DGrs2C=cV3V9_U4LWA7ms_Fix@?;X7*N7pC`?WHWVl8Vz0RELIBXX;HOsS_=Mv^YSG!7=suBV<7#YJgpA#-phnuc01%7K;BB&5{JP0Xus}%F!!nz$v5ymy<r+O@{G&8P6AF8kE&csUfp`83SBV2a6+`RQ`hTc>|I2TwB5b^^{9GQjX{kvQ?MLQdp)b`iu0_gVI`$OI1B1IrKd0;01oA=lNGXi&}Y#SL;!prTcl5?%+Q9Gk4G*xe4lKO`XK$bubsvuQ|6i=geA-)BSyl@lqc~bkP!Wn5E;Qs05v@0ME1HeBR1R94N)|R#8S;c{yaIRICs*YIf}esq%xx(%q;BclB2j-Dzq4uddfftAff<U$a<Cd1LKlKV{JX#t@K<G8pKHx?NW?NGVAz*(I4Im-rG8$8Y#OKjLS6op174KE+3PC-32vyq$mG%{+uRa%bMab$JtK<el`MkI*Ilm9}#<G|Ed_!hg|RiA&QZ6-|;HG)_v<7^zL8p;gAoEL`78%j7)mlE-unx;3cEnW&YU;h(R32>E#kfttq$0y&!xoiF9|5K7=f8Hkd&&{E4$%Y`Ww*Kp{v7FJQexAJ-fI_*!(W7#a7)w9^vUtih+J!AWHwcXK?_CcGu#3<sK<u8=O!>+VUauuZ>N@5aMk<Yu*Ji`^_mM$~raEa-ieV}7@2i0mHl6wI)u>MrU>QOq&MzQoy@2wsIQGXAjZULeW_wLIZ@0lD$a4$rV4@9uHK+u;%@Ml93_;i^kgh(nU*&vg$^Lok2qa-i4l0sZYN^p9qzyeYCP#V!$X^REwNvmZT&6DXgO;$qq?Sat0Oy9{X8l>^)JIzGHAoj*;t<Yzr7if1{tAl8-j-^XFonGiXj;BjGm;S_c!R!5XBd^fSd>!gOiEft9bfXMJK(ErD<RXImPiWyZI$ewESgoytppd(3Z~aO~Xf2(hC3KEv(uEpNm&q&e#AUR5bdjvoIWk?R$}k-zJvB1)Nz+DJUq06|Qb99I35_L%<e}u11CmqbA<+CUB=*l&zUiN@Jd|r#U(R5i>5Vm|(^idsvV!o_X{j6ZX+3>FCG{|6)n$}ahf+YBd+)TM_flg)cU<wJWjS<6Yg9@9d+_dgZ+R8?vk$6dWmL(ORF7VQH;&O<T7}S>Os}aQXQfWuoLca7FvmHnCrRM$>ro3h{Z4X}zJ*4e1g)@Azoer&nx5-gPNwIOwZHK<7KfKwdcJOXB!!ibhRDQO$jGx+LF1q<mbaq%t>w|5Eu%iQq?X0ZS|SKrf<ImYPvo)Q(^z^P3wd5k>(S7krghP^`kgM&$vR2r>p)$tonc7o>)y~avgj!+`B{0X=j1rpW~H8x@z8+XbsLs>m6X@nl3PbeTJ0wBwVsF;<TsjtpUZuIC|miijNn^R3jvpeZ}G1TqUVR)gP(IH<arulDD(JqNz%}E$w`Z(3{8;w@E2XEtBjyl@D@#EFIMO-R_ZURugR#9=0d5d0FTj#BD6F0)d4hICxn#z5?u*@v4xK7Ub>^l=si|02~1@kz0NhLji2M?v>V^VV5@3Zc*!m@5AkvUzS93&y;xdLGi!A?u`*bI{MrF-Em9NfC}l+0Gep`YMBFY!-cm&1IJ7-<p)|+!syYQub%bQm-Y_I>C9c*M)}s7YA(-S(ek>RHo~+_KG7!u0+26}?o$tVQ-Q)iJ7<Bd<=i;{<4@>ew;$cZr&|b+xYoSRNNHzLinj-^yA_K=E1DDbu*@gBJ`p=MojOiz)d76<{Yku0LW#}yQ#zU>gqRlwHw&pV0fm>-8l!UIlo{HHSl*tYukai1UBrH)&El#Cj;y#tvV38AGllfqkZeW*U2z2r8@ks>wTm*VI1bRhE$7!ety`ctl0nD<Q<|EXP(Fl4+Jvj$TqF)+kAkfeMTc9_SNz_h`P)`Zc2+ac%)|@u$D7v6)=ncvj><_G99PWldpKE#eBm!L!=*1A|-K?C<x8iaF?E4yJCzY8N*M|t>L)s0&+YMsnl8-<VI|HfF7WRWa)k28Wf-+VMpoaQyD(28Qi0fQ1-!(M3whtX+rr5wY*xW}Tq$|2p4ukMF>PcAkvoad7-y?L^$4RMy>m~4b4*eN1zgRv-U<C9#{!2T-mDc9xnja4JV~&PKx-I*$*)y@(oq$H5oNas?HO<ErZ2vN3LnN}H7P286*<d0Rjchn9X=#n*hKeW$>TW=Nr7LxoQE=KzkPZ8(zT5*dF|r{IvY`;N;d5%OZK#VzQg0nkLv<ca*0mtyUG%e_po4mau4y#=uFp8G#&8yW&*g1CFpZPhaC&Y%=`ak@60qNJ%S#<B3DwfqR8-GVCTvS$9Z9CmP;zp4FXV&wP!56lCL$nefcZW`K%Dj7@N5d>4q(1wREYhr_J2S<p_FFPGW>Tu{Z5gbnL2V)YR=yyAkO|<Kr{#Qb^M$8CW85X1oIsR^F0CcB}V?12J=NAAm$?=E`s?IA|PraASNOpPND3^MH#MWxwS7;$B!1K7xk%ndcrd4a;v0+td-WWewyAU$s=1JtL-Q0YMUfGwbSnY8Ot|a9K=l=?dWoAOBn9Du7j3y12w0cs7c%`dFvJ;rWVV7w+IGfzAQj|O>xs@m>VyBVZb6>Uug{k-qbafFI+YG+!d0lF1=KAVN%YXN?AK4{@<0Cv8-C%hpv_~KHvu8h49a@mLbPM*L5|O@$t_|DYlAk+9irMkDkFMzjIYNw(G!Y-Ec1G=5tNAg}b<uJl@^n_3kDA>i!ZJ2$KRZfNcYbWfm07^FSgk8;GNmToChpPVIdn{Mybyn4F>bcGA0ShrGqM&Fg7DdR1(Sm)80O-&lj-Im;LP*}{U;^-6G{E(><l?!iXz0oCPgu$*iPmXL12Vp2R<Tr60MPX^2Lj9@kXDp;4Z2V2l@!7j8V*pIe&k(>?4?X~2BUR5sX<>$&?I<Diz<rcyB91(oN1A^CiV(<(v4j$rd!JT|IxS5{@*GX9LC&?UKDHVe&q%+z{!8NijxKU0AcgmCCVb$P8O&PqeIf8Gsgco0{d0DldR}rG9t+w^XXlHM|cJ*$6-s1n?L2;JVb?|`@DfeH!jQORUI=D0bshR&FhoIie_(1H3pp&H~Y|}8kD?fr|&sZw?%W`UNP)8dm`1w%q$3P`9R?1RYA^bPHHMi8(&tlnh{oPi>*6fF^xv2B(z7DY8wUNQ5Ia717<)Vuti(MSl(uE<AW(^?{juw#BSm2Y;w@-Buwq~AY&{<kor(uJ}Yf~Mr9ksvqg4X>GR(~`$da_p0AGDCp)=zaVic^%t=v=v`Gvy$*Z=H_8W)G4H`VG``D+sY#(7eT^seUS7Xc#QzW2r1hq`WMZvNA}@NCTg1pxu2Cb<{Ya&k?zLwA=Ngqb`cBxm^_Fu5lt4!}$XNZV*Vw0|H5S5!!?3-*+*h?wX`=yCj#3lA^AklyLRX=0-oRq_M}Mc7pHQMm}hZd6CWJ0XCf*gbo8-%!zCx#n=hDW{+{dIJj?aiW3^tr4asC0<7%AvihV6ReaAM@Olh*BL=)113rTRKf-{+FyL?uum%R&0|TCkb_e>`aQz(yoXG8zj2Lik_pRi^fOBKO88P5Q_L$#cz}GO~9T?zD473LZTmx-5`mr$J#~AQg4A_4IcoPO(fUaUt6@6e}rF?iprG(d13VVemmzP8`1Y;y&@FIT*!iokL@{!;;UKxz!(ZLSfI@p+t2WxWtU?sX4EKRF|#i>`Y7!?VY^j-%mcx!{Tybi&ZUI(wdcf~8`UGvg-cY+_hC&4@3+u#X`9o$LjgFjQT;3{eqTtS_JE9u+dPc%BXj;04U(Zb*k`YE`dHU&@8&fpa~5WG*vg0Jbc7e?p3)O5+qM_0V+bk%DM45iL)tbeBRf&Y2!ku;Tk{F6A63)OVBM)&~h)b)X?F&_PXvc;7^z^@L0v_=S#dIWpAkYl6_&k61E0sP)B8i)T+TmBz!OA)d9FpajW8tGV9xNtr1>gXHS&l0=k7Va)v(Lg*a7pQ0z17BPDz$_~r*lmRZ(Uv{TEOpqY7ALHf#)Q?^Yhj&qPuKum7&cD73!AA;!WL=%uoW5zTO*gk*2?0rwG<hvY6zkC7lFt?O&`(?hzit@BZ2DjGEiAR4wTp2fl^u}P*|G=@@S_(R_z@~tAhg{>zIJ)WcONsaM3#3oz=N+r$)JDXs75*H$bPkPCCvt*1@it_HxCwoy)29T?Q@hl4>p&Pm?((LG$FU{V50Soh-MvGSc2+W&4CcnmmL^*lIw!0Z}>)o^A@9*#yN1G&iWE3Y2V9?W3KvE39)H9juM<$Y-FGlAx5Fpp;aglmIB@1t{eTDCGct%X%FLojX`2X)hV9?NANsOM5LZ%`_J%B^f9s2uisNN;wEhS&pa}8QRL7A^ab+H$=T(>JAyAcVwv%>RL*91M1CW#k2vacPyxPCH(6V{Cpq8%T^Q=oY(SOxK*=s*1{6mH|A`Z{sAh!Z%g%@ZPZ=1PgmF}okCsz6ZZd4hVb9)|1b9M<{J2)FJA?%atK=G7W~8;YNc_Jq3P&b%}ryp6h&z@+MxC5By`JjZOe&JZ%aZgcha65rM>y0_K_q|2z9iljM47$3-rfRZL3MOg%*S2XpG7A(9(#!JeWdya78@b4tI4>Zs`d*1Sho$j%u==k-q4Er3c`uwo5VnNy4E){NtcM!t_KN@jGab-!uty$7AS@9nc-4p*!mQtvfD3cg%zC=mOnQ3c4c+zk}uwIxQd3MoC3c5)Q3V49=nkb&;>AmGs4YCqv0$1)%jhz`bOJ)_V-Cw+>pbKc(f*s0gQ}`tU1#=_JjgpXew}p|{kZvr{Mjl3M&vTCWAPUMFb1{?K|;G%x+6EwFB*;I-CpT4=q`p!NDg>#c*<dkpuI6<V(YwB9Ocz26XY`K*L?wLH4a((5&gWAXJRuAH^Dy2i%nC|jv5?4ahgYv70Ha>U-tBqvhOnIv(-=j}buu;=`xUE}O_klxw~I%;ERp0%OAR-EeFM^r?wQCeL}v7m$BYCi9&ybPV0?7tV{zZ3Rf{oOz+L5IK=d3=B^vibPG;T_-LDLD~B1IiP^DLMpn_cy-8zr0`Yl<N>e134DLDedOtzkSmGg+A#U|IEc=R>KNd4f#W_0v9!%9@nzEOPlLY+7oqW1gg<A^k##|qcknDOmv1k(n)eghskzKcNwNT4bvT>Mdce!iwq-aEVrb#>;#w0k_yrTm8TjiPukFX92CO;DiTWg__qq(2^l&ZRV+$6g9rNQQ5ml{AWB}!&kzlVExz194!*W58XsgCZiThHl|&wv)BX?-vyhKF(B88$mK3zt!v-@&QA<isEx9V40WKg0uW>?(Mua}6oAjQJa4g!$DQFRxeF~SRq5K8);ZD?rhfo`yOU-#JHR4NDpZ`F_W<$i*r{>a+I?8Mm(;sQ5Y@i9yKeOZ@Et3<dIA>_ToTu}0f$qsURyoe;WH%R*wOmz}avhn)jb$u<CH=Ugbl|V$3+^K&d7xzE;XE0U(UCWDMc%`o@<~>{M)&y%o!~!d6YAMQNl%ld01ZKG^pcjSIgzMm(=ej7)L2eZBY93uGzGG@3@l!2>aD|(#fxZ;?m{iULZ|fwy)@+{mV`@MM(%)onrTJ(gq4xN-~VUt8?=k8tXu@G#j%1~&T{CtmO(dLVyG|EKjdxb4>5;mA|0SPK*#0b3>s-G?Tow|0O2xTiy&k&>yJ>R8{~uTlxS4<V|q;1=xLdP%HIQ(zbq<$5<SY#br+w~wY*v9@=_hav$ZqN&>B2T^YeUU(h7~mTjUKNlZVKrU&YBu$szk>heXM9sMRzG!YcTU5z<;GN?jC=vLNl;dR<Z@aKeoErN!sVmXdecr@YX@d6?zoHkOOaTMkZUnd!Nuro*U_OZ87MP&8KVDAm$cR8+@MCahv&ElQ@byti`Rdm(eYhw`NtEor^G{KSjq&E5kZ;yvNdyjPsqdrw!$f%875o+xirmX0C9^Z9^@J?6u8hg}9NtJd?Ot6{GI&IpL)rfA7aM<qY4m%<P)#SmVlk@OX)x74Qg(h7vx7hyOR;kb?($}##90<KG_{u2G5@Tr=Re$~Wmx*S-7Jex<`^aq-$6R5uqrmwUIRl~FjX>H1gTAf5cr7(5g2f6S4E_)#jW_u6hYfP~`DE=c%@j9ls-h0Mlycllp1-Tl<<~)>~Q&LtAqvA-WI`oJ-(+wI$7ik5Zrc-nrSC4T<>g7xG$`)f;Ee6tfYzY5+c6hpeO`Y^}80v7!jNyNT75-BedCw&R6(%2UA3%k<?mfmTzv5}$U)+P@aeY*o;#7b?r5gMZbwC!6q$l(vZhwl-<F+So+rwOk4)M_cwW#wp$egi~gIh{&E-v{v1(x|wDM@#vJe`#4v{Syo(zif1cf#^V(sUV3lVlc+lhrgv_R(m$j`lT8fL@-a8A9J+vs^3CMy*Q+^h>&|o#~nOVy6Q*gAQXTVE$4k@KBw^Kk8&Y2XVhz6Z$|n^tPq`na4-Ki?wyNch$!~?=0wQ-hs$C!twP2o?hJtmhp-Y6z&#y>|W^1<GV~rtv2dhd2SVmqpRH@AC@&No)29en23H&B5Q(Gj|4qWC*s9;X)E0Bxewf~st?=}0V@-^8!V20=J5glZ(~lO^o_;cWBI_{m-@g6QlcM63K$sO&V@jdCxl4ZLXrHE{iEn3c~c1g{1Ztt&|fbB8jOvJ;{&&z>I1h<gnp#ID1~H@mr!~HW29a1S7{X7E7gOmq(pFr<P46KG{HU+H`s~a1;6C`!TNkAScA6*EAirBSsoiK$zKPHbG=|O&JZj~4}ukGd9W_E3AUj&UU|CUm7~jETDlbs(&Jz>y$hb=c)?wqF?62iDsB;6!2{6FM1NgyCm#x);H$yA{K7+F^|DBEuO1vjBsIdy-SdH=SNHMv>RsVtp$)6*154$fMtup()c{lb*2emOn^P6*P!+4RLf6wxAM$}Z_`p*u`v4){r9OJf2N$u*K0;?6XJ-1|BD@?H@%Nd>^MQ!q1}z=js7Zob<auzroDA-k^}+ozJ9t!j2Cqn+;8V%(8Akqz#PJGp(5ucdUMqg)_2-A)Y>xK!@Ez|3-=>Uwo6|z2l;a!Rny>I+KF@RbIBL>9KE_+1URLrmT=|pzbF}(MLgY~jt}N*}J1SUQXqQKll~#o?A3x8>wFP)=F`ly=&s~kzY{F}I^Bh#hl~}7S@`(4z2R^Qe_`GK4D_WUvXdAwTT5wxe@NHYnckD7py8u6QIry2w*j*bAy8aT!O_AhospNNirH=bmdb(#a+x;o)11u*40eOyWND_#zr2`2yB9KVu2a<%&M2_&`=2*bZ(I;-Uo^>;Ihx=ZayGc6TjnNTqi1u}THNr(`Yu8eny4qULmC~9nT&ueTTE$|t685yBZPJR0>_;_(A<$CryG3E{^QzNuXvcKWj)|Z&O*Tpl%=jIdAtz*P=rrFs(hJtSi?ozBXq%#6M>fN@pOoTqS8~Z8|N6c&O)RA8P$k2$GWmE9^yM-w#iO+xchm}8Nh?C>RiuPk$$P0)JSaeKv)1(HX+3X@Hud^wYp=aVculmgS4&5Dm2|pSN|$>@bcdH;&w9D_iI>v?UJiKINB-Yc-3+AVoB!cVWIy6)o0o&r1I4|ZT-VFZ9lZS9-z&lsyiy$HRpM1%EpT)b-s83BBVHdq<Bj2q-aNkQZRQ)^S-$1HM06!Ybft&>t;EsXfgkcH#L`lZ;obZfUzRX_CW+XS43YrWES;3cDm21se2rBZgVkAvRXT*#T8>p4i`DCnRctKdq#{-|A6EAhtZQO9C}DD$|B~nYS_4?O4E#__bF_ZRcXS9MYB?fm6W_8+e8Xb+s!PBZT{xd{rTB=e&3jx+-s~cHmFvq<ZU|3sW4OPY#2wuCT-VLy;%+vlcXMc)k3bTx0SpJW1QPLsKtf3rh%ZF~aik%luLq)V45D!zqVhbV^LMvb<GZDr+D*}{uD|AWZM2B1uBBWKE$0GS!7d}B79*loXeEg7D%wUr)5=;$vuk6htya)d5s=}Las|frxXzT_V4F?4UsgjVFW2|7*iy;@_@nt28G`>lLsneNg2yuAIqC7-6nITSyf&bt_)m@GXBq+f-3rXrm^W%2o}-`fV6DQfwGx*@bfrafWz-7Z3oYmE(Nf-QE#hJ9UMtP&RoB#BL5&Yq`5o+X9xSsCY%>O|(*x|&5G+&#Y?LUtg&zbr@|NHR9v)oJHG=DD+dpR}S94djjJqn`-72Z(21*uJOJchW{K|gAChg&KHi?g03qE3%_$UP12}{6d^f$h&XFw5a__2<|Mz<H$MiNVFN<6KM=@o~xOeh)U5dvesl#~Ssq3`5#X(e^>Q+)(h0|`hyz9FCUCMnP3BtN&3bX-^*$KnTcg%8jbnaZ(c2N#ta+#YuBdl1xq&BQU9Pcp&xG|&>#4R;!?MP!K<kbRm<?n3sOrq-;QKx@D?HN%#*6aV{=U+Fx#17UhzpUDwRD7!45Y_Zz1-Xdg;jg-})Z+E>Yn=L4NT~;~k>dJkrhv!yl+JDYX?kY3jIRRcyU3vLG=O*KF*c2asUrym4wUJutx(<@rRbtPj<C}=}gLaUAwrRY?n!`zFfWp2GET!?lB)Eg=7Mr51C@r@(w9zKge%nkJ>;^q@LLO)!g{#a3L#I*=<DPCI&v3u+E_aC^h0aaJEz?sgOGFc`5MJJl&f5rjW<S##JBC5t<5-S3zDvuAT?tO+n&8*<<CHE6xFA`9Om3m1gECI$%1b<#ls$U_>An|3pTozjFK@I4JjV+0cb1gD(l=aIf8{i~lV0m$sO+&B(%3Aa)Rqx${|{G5PrG!w7Cb%O4(d>wroF7WM!?5(((AxdX$E|$SEQ}QmIx~<eXNZPvxyKQn~_I1WQ!9y<uc1dS6R)q(~NGIR&oopqx(fCxl6h&bdK`>n`@jlG(qUCMAFg<$p~vEOKgPfw4ddS-IE(GEh46gJaSRM1$_&=b_?}|>#h%6dA;tE>S=qTdu%TjW{%FWzB&S;q>B~OI+j%P>l+xhU*#zb+d*9{b9C(g$2<Bdem9lntn!|-p$6vG@?03opqvip+PZ{W>0a)mH+Z7H<rS8Y4_RiuXGmeIBw4Hu6m4VaY%OG>wUnRHUPS+`)zOqzNsC!wZD^Uahb4qxeXC0l729-=9@j;BRfp;W_*pQX#%MY?-uD_K7xjg#*9UN%SEZ{Smzugw^6C;0&3JyVJy2a5@Cj7s?V5sD!LQDj3p_*C@l+Yllcgit%IIgpb>&rjm$&mlKEXet8cyW*P(?|&wdCbGQj^O|R}j%8&MoUXn_Q&Lf1jKqhiHX7gON{22Q@F<fN}a$+hN7}z+?>JHdvN1Xn#WgB(6Wv&&4#aBn1;@kY`}SLueOBQW+>FE%=F)<C8E%KS98ak&n2I#NpCt(?|*!qHJ_S%F#g>p$#$+_g(P!xytT3Ep)f&uzNy}-3N{vNXp@X{9HEh1=kJq=4OF8+%m8iZ8X;nb6hs;Qw|R+&T+$P(BrTMbU3UDEkxTN{l;O%sc6`zlse3j1fsp)0(-stfjQpYKyS2Ppr0StlTvE;fr{dOjd9=pltIhWLaj`PVP7AkZpGDaIb450@ND6_2%u)5%9fS|ZB?#o9l5NH;BbrLxVAQQa`|D~Nej{TN58Q}QBeeSYU@a1RlVOVi+4YCuJW(mecj^y2HPz9Ev430R227XjQjTg|G^<ff1j(o%8DT{2fI~t#3h2wZNd+DA?4v%bVT;ZV2)+Qc%fa;CjJ2tcHw`Vs~k?fz-dX<Z0dh<w(?YpaY^x<`ThyMp>vh}Q;mc2iTfbs+*@hsUdSL9Epy#P+3F6;Ik#S(LP?7os!3f(%@X=@>bzRoCDO|F3a0g}*08l`C!*g~OIs~1V0kr*CDvrfJ%uuPj?#ER*UC1XBT+h5zS9Bnm3|{-wUcB(Fb9$MSG6r~(@s2FyK{f-4_7^!E9y+nu0Qd|x(~^4jUMP9bjd!Zqn4X?+2^#yy3o%yp4MZxH^887u^8Iz64OzapDw#v^w4#p58&EFZZ79=8@Q4?#9z6~JkZ_eIqoIzaBulK;?F->x*2|I%sZhH=ex2z!e!^L9sG~I;)ZsP>)Beg<I(TRUt1j>Zbf*WeagRBBEF6qLl%&XXv>G_`&0SWipV6e)O_nIKiULYWoyx%lX><^Cc1<Y>9Wh0uB?=IwdGUSI2MIP{C%$SSpQt*LjJMEg(xT#0^w((02c!7k`K73r%>C~fkKGdPoetof^O~tto;f);KM)X*sm0jlq;l+kN<JbadI6lF~EE&q6ef1rP0A|Czvz6l>(N!ovyOmX*Vr>Ah{16Zd-tMQp7Fx!BJL*qx2Gy76GC-N+N+o7-x6j3P(|t4=KVyDI#@2UH(B@2`#-u0yjhF94A+5CmVw2q&85CNKzq1?o$}Ar}#X8QgBtu%t@#q-J~i=i)OTf6Vi2hh5ugWinNFO(i;AW7VsVVK~mBrsZA54Hk4m#X~~bIGjEr^pym<WS$^QEu&3E%JI9yP^hWN}9r5UlrlNgXn6_v=TC2TimCm3Qx&v)AtwSN-YPslu)kFc0pa(XF{(@CaZohCrgu@s1fP33p1W_38cZvBWs&hJ*Nou=nQag}DHu!KkHKEI_9b5|C=>nF>o&#m{p?#q{t&L8#9@^f%(-JmD6WA2FV>4uf&6W-FQl7|t*vqTn_>(XMyL5r9!A8y1dotQYdRS^{3WZtTDxehBl~_>FkE|U^WM^Jv5j+5GJ@j)yro^(^bl=KiCb?*tC8KfrCw-&WsVQb!1v4(B-6;z~D5a*P1oDu=WCJMS6RE8twQY_R#Hdo*RAB`FV;j!rtv~OvZ+MNhM*=kA$yS4hSt<V3a&dP{!<{V-w?nmWt#?quPoUj`{$lO~S^Kqq$9?r{9-?3Ic&!KNRE2-k5-6(qP}8!)#--yAnoN>ue95n|Fp3SZi5qCLoTKUTlICa}TBI4VL&a&M)}q}Y?&I2nuILa@!$f+cvpEd+N~tS3hpy!^`ZL$l4Y>EuJP7@1xV{XJZ`C<`R44PV2+D`roBx1{SN%fbYiUWTSz)H)OHO$u1?9Yy{QE3qcSa_=9Wu!+mvQcU8R>?~K-WWhy4KR()t5%Ds#I~Mq@XK+K*%m(E+apOYCP{!!EvVGnJzg;qHT<R30zN)$DPYgPhA1J;7WnDs?sV~pJuz(G|u&)L2fAZbl+1Kx18F$9n{*Lp;qob+IQ4G5RbaRy!Q;`qCtU@G%iq`W(OM5sz7Vn9f+U{fnM}9(4Spk2&WH>;1YpR+&D0rBhk)8e>1M1!{g5by(AEbkhFo;QXtS!DhH}dqd-Y%AIK#=18HSoAfAkH?=au{GRa>7g!3DXA4sFI1ErM%UrJ11fZPkrl(V3f9f9MrFmOkP2VP6NFejD563HiFY509uMm`%B&db8GaU|N$(9aN-hTeuHqBCJeKLuhigWD7lI7YPtKU3kr49XDbPw@jSykMZT_bQOad+gqL_uLupu3Le2IQp%;SFXGlbQvkW3!@D7lnUE<s*UO&VJm5z&8DA1->)}}-r4}p06F@Z_2Edg%g{e-!}w3I@+U~QO14tk+fE4X^Rm#M$qp9=dzMM=LDt5&)_<S-yTU*Bmyfvayup2q3eklpK*#rYEx3!T$IV<7uIY+$IhTbCgAQ_9kTZfJ(%4B*#s*GoGx%fs77W+~ZE^I|aB}q^?xH!P9_O685!!biwC^~ssr|T_cHz$YCF)>3BuWjQk3`v^75E4=@(r}Fw2C;bfkde%S@laPtX-s{_LDj~PMX7tw%3g?ug9ggMoWM7<U30vL#((AwI*mI(f>jE!&vmTlhV!ZWBz|hbC*c!xGYl96_vuS3aolPNc$E7cf_wS-y800GFRKZ^#7IW&@e0f)1a{?FF}9*Iw8BTyDbgfdFkyA$Q0;?Rc?+Pa6{y(YbVd~JA<IZcuq8#UDdSqvwmu$G@~^^n-hJ4Ubw9Bbe#lsJTyZW5MT{C0FnC>NMVYS^p@w+NN%8}{Og45mvVrQ$Ua_(b|Csq<t!J6p-&^v8FH5HX)-ziF})dLdWm+S?{z$l()Bb@FH;|5`o?lncWZ)nB>K2+S80@E`rc)xC9X1Uac$|O8$$Qp9A>wk)4Bu5-t*Y++t3h?c#(TfSpucNm)Mewd>B?{5r!~KR&W<6v?kJsYe*ih1bJ8<Ww9b}<Z3*X>+m;_k6&<SF3bZt6;CCPSJ8bwM5j2Kc8JnS$wYIdGEJ3^G*%|kNZCZg<sOaHL@=ABX}Wfx#X6Zbg+2&#6AW)`G(-lWs`TTr_5*K$V0mB%B)MIZYS`id_M5D?ck;-B`ia{DtVJPSC{b<_w!W{VaZUM}D~^hm7~=W?rWz!IZ6)hLQ>`?0v{+P0&rnvKN%8ed?@!I>J(p<jzAX0cN=NUW<nx~L2k#F)LXKxrO722=xjfb2RFE})&?LG<o9Gva-DMn`e&8ZBmfO)#o<W281P$S5m|r{^BROb_RHNC_o|eflxRV96Uw)yBas}f0H8wRNr_k)2Un?O|zT^n)iv*d>y}|CS^)xKP3$AGKxfrTZK2)Y$sDwFeG}^VC-!5_qd(Tx|YHom;c65#SJJ*wEx$&Ur#eC6i;kWLHq;{7egzrcv_gJQdzJUFuJa#WMiF>N0+<k55ZiK#zahp4=(Qd27cgrn4gz#M#OSihzcq}JselacQDry>6L*7E-U2t_}yQ?FMTusnvbtFhd`O1})&s}~g;j&70mkRfdC-Lorh&|<Zc9mb*VSZ*CQFZ5|x{u{2)*b%35gsco0n3EvCJ%kBM`nF11@yjD&~s8>cS%R6zpPS#{}VwNuIZV|OTR!OY3i;>NjFb2AT<Ln7eBWczG6H0fDPph_8Bj+#5@CrYn(3Nq1pjdlm|BU5AG?ya1R-Zwp!?a5cKDZJe241IM|{YoP(D@p>3e8e2~85D^!(VKvjf!7v&Rgu9WiHNK-F|^b5Y?tH5S27k}@y=U(0dZsc9%Qk0Z4QB96dBk4WurbqOSe&u|0f;-V(c%N;2l{QLZS|^{;S{aIVJNm!VHqAkMwKY<GHvOvS=#j;v_g0bPgX%NcCN60&xS<Q@Ual2SgB951F7eesBFYw84q6;Y#1(-KxI6|AufWp|;punqviG)0650UCWEG{b#gj@{<hnXrnrUlkqdBCL{4QN(yL6MGXg@<gvB1knGjLK}?j)5spA@EdNax*>kVf)*Oz#e+c?i>8foYGy^gCb~Dh6NCVqm|QgYI~3DCo`Q6y8P7O9{9Vma#FGvlEsz63aUh%RB|kJqOFa2+O}5+prSbu?pL=65F#J+q4MVH3!=^1=}|g+Zc)M?1XJ?jP0$2ZO)7BPT_J<(6ysGZXWG-S17yxHe@2*XE&vprPY0KmZRmZ6w`fDOsexCA24El<Smtg8(nN^sg&KMKCV2JXCExtODX2V`sip^{-1M=S383{@y}@Rk?UXoL;Ro5Zc8q@62c|?41~@#9?KM<mlWiEA=KscULuMDUQ%7kC3pQdMcZJ#2l?Qe)CS1yzsl$;Ua>j^!p}r`WW9eLaIAlQdjPHYxATCL`?hy1GP5l*vb?Jd`&(QDrtiK>!pH3$Z?s=|K4NDAbnifG3DcJgI`$84uG_ewM)DV0kn74L{zB$)Lut&-B?Y(RYy34Y0jKxi30#Tia~j@AZ`nU<?mq1jp&#WFnknUJytD=1jisTo4($c>|Dc(ggnmS^+NIT@XuqPjP^M{Mf-AuU_t2%hMAz{(-6kn?w=~xMG7pa6k?z-mp~HB#;oo)ohc2~TI@4O}XdAD+ZIgawzrvco)4VPT7%aQ|fq7oQeAl^}p%r*3hut%XoM<fqPU`?0INdGOJ?=Yw;2K#Rm(8--YpZD6t*Q01u2$Ik>k}KPv+?^Y*+kTn@iM_iN>TWN2QbHTtSO9gMNVPa=!V6?j2=)w-9vSCI^{*xN}@$PPuY7RhfzDmhK>onFG;-@eADx=Z%KF%>PCI+dT#2+ap^~TikfkTQ_yy9NXvN+&Ef|%QHs)NnSi?Zh(>EAnuyGwrB7(N6{hXh55jLdJ+;>y*Jb0};Q9LQJ09c~@@lt}Z$h9Xb<tAOJ)?Y(<rJ5Kv_h)-aB1nbU7*`;y!hV%lF$dOfI{#AFCIFN7cYt6(YRDS1fuC7te_2agf7q%?05oB$A!2ux8UwPhUf7XKE;n<hEqy5sU)?ei*%O>_;-~om4mWPuF4U4Dz`LD{?H5>TZ?IGt*tq<J$~x1m31<Di}fo#suB7^ds!0gW5uw)4fGrPMmyU$ZDmWef&HRY?VJ{|hmci&>PPM)>~|Wu0av;Y#$=f*A!A%Q>Fg>=b;Lj_SCJpO(!9|X;K434*KmnAiG84}c8liQ9-8mQ(=}AaWT=ca-4PxJg52Wn@MBcQl&FlA5j}&@Zh-WA;BIL$cTOv~eH!7`=rs3(ZgKtfvTLC+u9U@dsVsxVSROlJ#cZLKwO&@<Dx*z_nLM@Jy2sM%50*@aSRC!5e`$Tpw6uR}njY7<x<!7|g>pe>$#I=1yY)L+t6f8<l8w+Z(nT{$O;yPyw<NY~<=ZlmH%TiVDfzfQf8Y$fpB_*Ff9sZL8T`stnns7|$GS)j>GWE!O0>qv88G~I`$QI7K^be6<ZJsv>RAgge|t%R;C=(+d%=3}dX(b+)`_dbc&D<@>A4k!!A?i>)T91-m73|#R8~hqEHwn7W+av;UW}~qo=7(cr5w=CAG~Nj?mgt$-ZSp#y@nhj2)KB3hSJa+$_2cnLv)2==m2M=4P1|w@<^J^+h{6E>O{#5%J_mN$Uw-YWi&&M(|mbBD>MPLZcaJ~Lw{MD(^LJ1MTc@KNTh-=y$B-cf#p0=SMYlMk<X(4Qs>G?I#t4Tgp}3Z(h!v`LO+-9v=B6RDp?>wSuHnZi~J(HWfsD<ryP|Ua*U&VXm_ax^wn=<miCfu8Y!2tIlt>DDETRxQKPh|uF}tRhc?v{+Cgt=4}GouEiN`XqmHmrI?@`U?TP*b?Ptpn(mS<1!nm>BM>xOLLJ(FNTyl-&GQvgVhC3^akShgoR$jUzlxrZAKXsM(4-}#!t|SCqL5RETaAIkp+T+s^g!B=&mc{MjqV70HAdKg`TYT0%0OdcGeC~y`KqyZ~C?7*8|K)CLPIploxkEbGZPaCMz8-ZW^^xmh&egOuE|2AQ@vM|Rw5qnpYT68|Z4p)r|JJa42<oI(THjkiy=~!o*iz{_i><Rk&Lj1X_S9qAT7T9rbf#9)0Z8yKH8&OXE0UrBX69HD3&k)N#g#LlpHn_0mM!+dE%lU-f66DfMDYV8BNg&vyOsZiE&4|YIe5Ac{e}02{toY)q|z%=8Ie8|?G8PQJvyvebgMSdB|1bWV3)qpvszbUG`A(vFv}q~tgNiFS~A$0N=<8p96+tLRw(^V8S{nAF3qt)^w%sQt=HdZte&I}x{Ru6Kgz8&D7mIY^}XZ$A<Gf_9YcSMf0y4P_78gxcm@nZd+&EH?0rD&htXL|LQ#|vcuvP)7v9r84yT{F5iJ4T&f@Ke{pX1JjEMcu(e{Ep0`1FAS}Zpq27|O)Q`0#uL=W|IScR_;_dU3f4o0yahY~uCzt<VORcG-{odN$mO|ro+f2M<_v-XhD`jsq3-0wu(U)0p{1aTjfoB9#1q>|a1NqRx=eGWI8QS<S8&5P{G$tyG~4~C3vtVubq#^Nw}N7v;675<mPSga+m+{Gak3t{PVOLqL4gqob+Y8W^whL6LnZk2=lqpajP;H=5=HII^7JVbKB&<1z_--Mdj!b9L1M?qUm=30<_dHF|9%v<Rll*KK+O-K1HZHByDCfTtZm1&Z+L3JET!(=fO#sRd^sFFgHG##pBQCg<8K@;uhD7NXAPM~)h#ffzlCa{@n>2Cg75Asw5%@#d|r8+7BJt#RrleKiSe66cwqDIL|ogfFbpWM)P5`*d#hBQyE=`@oH<{6Fo9?;^{-U_)5R>(eB0{4+VbZK<23)k7MfcA1Fw5BVk;jWSj68H=p(PCFxB2lO6x=fPGeJpX|)}Go;K5e^rv(4rOpxy~q8G0-k#(0a{>N4oDj@$^F&_`?YEbYmAbP7Mk7*pvUsgBG+1wy5`Di8DuYU)`K(P5~it*E9;P**1CZ=jpRTG#R;=xb;!YmK1qg`gjXpr3%CpN62Hj-a2$%WMLF1NmIWdU8VhiteKJZ?)Vs#o|*}XphfzKjniCNvU5`K+Ab=G=cY2t|I7thujt_Cp%Qm?@&3rp>ifc<+OpyDG8O60xIV%RL(X0bO0)69aPRjsGJ#4Ig_Dspt5L+mcial#@^k)U9&>rbVk`(iILprA|Sfft|m`$k$k{K@dvkE3cIt?)7_Pg?wP!IFSRn<>r@ciHg`quxRVyw?WH0<XN1vm|J$BJ7$lH0?0*)mm&<|cIjE@rK0S1z9FPvOU#g%4ghQ{yfv$cb%lLxK;+--EmZL9!592dTYI1KW4C9lATM2Vhj^>7ZfE(~)v_sKv!>zaqcjBDfn-lRcde7feG%u&qypwkF1zL^rwm{<0bO}d_SD{hT0rBfA<<)3Up$`hscr;zJ(gH0<tF;mB)UI?|2UE08q4zL6i4e>FTWVEw2e&~y57j-q80`V{qjjS&;v<bNkit3zs$np)vnvW%V;Q66P{hJznZ}d#@&fZbjrp#Y{V-p9G&L{KOgs$6s)Lr`&$Sw;r7@?|&Kz3@(H}aE?&(Up2#0i3uYro*&=yNX>n#thv6{5nB51A6q)oP$cH1L5={}-cE)TtSwK#!`;9PDLG}e6X;WnXw9pe4&BENFCQP>_!eH12NsqaA>;~r~f>|<RNsQxHWi`^zYi~{w@jj}KoVV}5KRu~1Us{6<q*duFcd##<#v<@gx?NO>)LxK4pxND$q>@&S)W#ISn>Pl#@X%<fh=^O2=x3#ez(Q3LzOXyV1qrH&T4Uj#N5KOZ*01xsOS@lSNmrD>#`z({Jwqi2fYRCX<F0HJyRJPs{Zi6JYjo?Q%2L5m?ipFT}hWsgQeK~=3qG)SKJFG1IV41161ww~gmegM;lTM|C+7>}r(EB}fjLRY9kna>~p-t{R<~t}FYZ0hJDItt;CeBYKIRP~ceG$(E`hj-Q4q8Rg6oso(xipREZiM^OI6g#^_!0deu_2ejX(hOFtF)q{G61AKonFamjwAaxlU(95@OI7QE%!&2jna>)EcdY{+!qC}zh&gX7Kcac?_kO6JYSFSYTd-UbO}nrbbbKO7SsWfOnXW`jX=rhfCAH2#%dd|W?MOoel)IokOIje0CMYSt)SCGWw^a=(%xA6p?V$M^t(=n7M=~6G!KGezBNJH8~w?+zCtJ19vy0z-~ygNE(NuLO91tqPIJ2)n%or;&y|&ER|WpAhOBh8LT<M++RxF?hwI5)Sq{1)`~WiHtV_qcTmoKgLAc&0Jk>7oXxoE%uE2aJW8S@~m|xP`(``x*T;eb~2#dBE%5)|7qxrm$X7FK}5~|QiP@!SU<Qw{4=3=S$(`r!I9*qlCnvG(#63R^rE&{s#Qb+MPROMe_a9`;<l$ov4Nq5RBohQSzzqHf_QXX|TT>g?IazX+!oBxt_{9f`v)_)M;WAYKt1>JmuE7hekXO^#6WiZ{7CD_<wv_W3eLj9DcYF!k;;WSjY(_oFEp_Y@zfX1iUG+Jc)keDx#l&R>EE61^2Th8f5@E5R*{oOWR?oRMUcTHkJF_uIU_CPYO2eCebZO#-rmvN_#gl%3A+x)9*q(SF@T<o<Khi$F{+uRnmxhHJ%Ky2P{*k;&P6qu>jU&>iGj<M#v$|`Yt3+Jpzgr|CwHo`#+(_z$D>rf%6niO&yE@F}QQd*&q_@7QV4FxsSd&SMX_gs)1tTKXBddLi!CNt${iIOw2M4rhSn93cR9=53v)J%1Fo#y%xY-G6h(~3F*T67|u(D%9wdh~?Og8G|jsr7p+s}rp?bonr7@<ke9yR>=et%O%0J)YjB)-aa?D^L`ryMp}eszZ<0!phV}`K~4T(NF3s@H<x&hC2rzbg6l*i^a3;6_2uC5m39hvn}G5HjEouYp!Eu`EyInH8cj)dV=eqv^UgY5WB6pvsUE38qTBiBc3g<d9B>!gL0g2$_{=fYa}V=nIH45D>JD$h@0%+y?aFXnf@R4-a1OEtNRvRwyO#5?i!rn4j~XEKyYbX5+t}g!6DFSAOyD%+(Llh?(U6y18Ja<;MBSEbolap<9C1epEvFs<K6M@U@Uf>Q|DBjz4w}P%~@S_w!a6c-Q$O5p(sR&j|cvj-T&(kp8i><G>XqeuTz@XU8bfKE_o5>++|z*&pM^L0EZ#uEuMNCy>e+xY#|`l!x8_iQyN9#wir+0eE)U)*MkGU9=%R!8UIiEqbMk~qJ!|5sHs$i2n_Q>a`FUe#6QX?<o_y2$Wy#lZt)g*&Ii=-S;)*gnuA|zY57EJOFGa_Ux=a~A%>R0>u$9;a>TO8c`F6UQ%7!FN4aYw<c`gho3>i6*d94+=W$Gg?6g<N_Yhg=lE`G2QNDM%r2{CYJ_Ot65N_FBWr^>;f&;6{$6Xa(gqiP)nXl%ub9$GQo>`Fg*e#j@oK10qX}6m}&)izh;P!G&cb133jjeYN_#Uv80@(TzZ5I^2pWQ9l;V#N8cUaB+p_$xbE$b#|sOzO&T_YXtO6!lHym_F%rFL0Y*#=!>6VSHPU#)`9vJ5&-gW6j!YbdC-C`dIfXn2Fhm3i`7#>*WUEN6h4z0yjSNduWAwWXhYEls65{#BFWaJpF#vHxB>w5+_96!MN=N|4W~@dk~}KWkDRq#2<`^C5LV=b~DNvuImRqJua@r_wuJMbGpQV11A7n^A;iL|d97tsy<PZuA~?F~sI_68nv_+CG@7^IYBT@V6GlgQ0+DIN^<e&UqIL0~{Lz6iZ6D7}Cgz^s~39yHU`qcjU00lUue|UfEiWX|pwzjnW*}MGK+Um$s6io%CASM62js)b>L#pR2SqfL~Y#X$~0k)LKVlK>@vn#ks8+<%lMgbx=Y-sbNTh(pcU}3HsntL3h5V!*+?5+eVsXlW2goqYmg%3yVjgdX*Z0yh3#>HAfY12aVQS{goL#ngbHs2tRUGR?rKX#>r$jmz18|TH5h=(Dr6&%=aY}BivZ3NDJvB?PQVkl;bj7UgA1Z$x0;ier+nZKwgAvPp`|goNm=`(Vww;2DUmJmGiR2({NPG(@2B;Hd%kSO-PZ;AhY+{7Q|H^alkF}gCg8<dhDLi>p)z#KrT)csKi+UEx34~57!Ee=MI7SJSMP?mjrh4p}<j&44jh$fh$rha6?)KZc13-y6g^w%U^*Lnl-RX>jhTp@W2dR6Zl>)2U?m1Dq7}1PAeCPYfar_>jUjQ(X9aL$Jl1q+K#%?cEu&PKP}2$*+EA(*Tt}&F0Os$5?DHy5NbWXE_N}sgLzuOp2~ah!+tx2^069PYm$_N)=Ca-^3qE3c~Iykea*A=EL86*?w}(;qmB4WSk}TIg&Y#j>173{ltG*XJ~OeT<K%pbGx7*7$R)WN{ly(=9sfw(co!An7etcNI|28y2rlM(iSSxzZm+WT@`~y%FOS9ba$0q?<GsRm%=^N{^6I%tUMDxq8|$`sD_xX#CQ!v|9f;`_b_cw;ZfG#l6$_rQC&54Lm*7$h{kU%Ejo@tkEjUj{27l4e;0nzf{9P@$OD+YE%i7>o854XgEj*DDUNTAQ<>6;uMLyxR;8orr4)bPlCvPj)^saJYxU1BZi5*p>C)AOy&{R51+h{XI&`M4~^WnFqb6cpusZfNwX*5TDTsO2Tjg`J|Tfe|{ouUQuo>ppB+5)G1MElWIT}V&ihy!5%w3dX6STU|;jkuEy;4qs7-LwTR^&&sF=aL*4E$uSNH?Ek3L2GSv$XC}%<G2A@%#G4-+$5dsrt3~OM<2WSmc}ixT4+bO*|y0|vj=XROX<FMRa{rs$2D_{-B<36E9ii{Kvwet)$CTFo9zxvv$=td)<1B;>IB|e#*h^HIHZ7X45_SxLqfGeNE?kA(n*eobd^aVouy_-8%Z3}h%bj!=EWfexJO8Gt`K;|DFdhJSzrkr5A>(ifhsgLkc0-gE7Z}=rRJ^~H2~i0(C4nNkjhpUmzPO4*y?N)L#nuQn%AB4Z!c)m5OH}hcjUq3|7<NjqMRG3n2RZLh^NqExqt}5zh<IkT7g!B8#d}t_@r5M6nqh`2kC)c23!8g@sPn;P2sd-bEqYR@=nUrEE#V?dkNcb;5w3-N`8F}kN+n`;$`Wf2W6!GCew75EYzWpJ>SSCtspx!6TE9s4$1{N<X?@;3)S9Hwj*w7CspmD8R2lsfKeLiQ0<C>F-m`e5L%?m!6%z_ukP3LdP*OHQ&_KA3cY3d^|n<<+YZ~quz#kW0_*O#eYzQne7W7%8TJa2&`_r0YeSbp{S|^Ux@@X07qTIbY=`&zf)2TJaty=hAR>#q6Z)Mys59I)-Rst9q?>E;-8lQq^|b1)G3<F+8|X6H1jjbZuG(VTXe(@jt+Lj((!Q`|mdSoGXLIy{P1O_jgKn^aa15RF2Wz6et%^d1YCSl;N*1D}G*S!bNzJM2Gz<EdT3>4dORj2#<%QKkCFvl?ZJ2DdpJlGCkP)^`+SyU5Y8NE8-H<pI!GFRj9I!}UU=O(~Dpq+5=M;9Bo}w-swRyDEhC^bvrjBrVwJime(#MojcTg$~qj*}MLNqN2Y66k}3&}6sG^Um=n?qQbJ-5xa-EP=OP+~Qg$`ZMJdLH$Dx~r%STop~}D#;C4oTaXy^a9)}x;T;=>hgu11{7EF8Ys&jtsW1w%-midb0htYYrt_-0Tot)xvL`cxrQ|5Mxem<e1`|}D*llN@EWepCpinhV3O2yQ!3Ja=|yW~Db1A|a1kkKtTup?m`>yLJWaJka1Z`BQAg5g+m3?%oKw1N{H4oA-R&vWw9Qn|hD0xG7-BKKS9;Wo)G+U^R)wK`3oXCG*Yu#-G?a|5P(hwY^|>7l;liNd7<8X*awgirt!NQ1q4E5b21^<0C6lQ;991tA*TJyM<Mk#jvYfQTIuo=T$H0UXcImmDtI6|Rf4<`8N*cFSTDmi`!r^`0BdzM9bi8}4$6bWQc2}&DJ8Hw+CfnlX*)unc$_KK`zwiR&jzXNKC7KM#txubEG93b9uj(86%d&6+`-<~hM{WSGKNPZloo(cMc0khGX=!HRvd}I|q=joiJFR`}05Wr<M%hBkY(H3S>u7`QD{N)4z52#(=s|l8hKvncl?qNatDJ`19Q6-g+9GDVv#=effu<8$0OGKP+oNG_t8Q}Z^oCnvA#RrCa^tOr8*E)&XPe}j+G<zDj<~{h*QK|h`@|)&D3`;|q5l5iYS=8-!Uni5*2oRCVyMkY+!TG{X6Zq<Q0Ka(+S9Gn%5Jr$a%&{gt(I+WrA%;3F{BHnsGBA6+!Q$JF}%wS<k_w>_jk=X)YahPt`w(+3?`SD?%D_7;tu@|jLfx_G}b0iZ|g$eT6L<2>8l9yR}AJaw{D<JI*w9kb4sZBDV7Qa<Rl1qHcVjKk9es7GN#!6koYUeA#!4}5Zcv3{g4BoUIZ<(vC;AOX<yn5|7+s@X_=zqU#E4~+kW_L9nIK(A6_v~fN_C)=p6jOx7ybajqS$zL1W$5)Y`?Ta(0}u*cggqpL_50mG@Yed-t@lcUwb{;Tw?Q-yy>@Q&PS~1$YtF;|?^Ki_&V2iE43+)6-6Fh74as6ZkPQyd*Mw;>QdxhYX)a6Z9@JJP+-(?sN-6Ii@}0qAnA6aJAt!2J$U8Pcpl0@*OgKgTwnG!y6;R7a_wRBE$0{!@DBG*CE5B+&q`l4Rfu*G_7r{%W2qW*KECc*2|^zKR(mHz%=W?G#$Y-Il(lMV4B~+Gy`2`sp{fNT6+P(b&f&%yw*nZREU8=mK{v<3{0~T{<SxlCjUpKna4HZ)EY@DFwG4f#LIXp_u;ktRkZYa34fQCu0w+ClYz8aego4)f@yMsX*z;w=F<;)n#LQ$Klv+A)}_TZfPMqP?x9Kn`<Min#dFb<-_;M4<r03NEO+(epJe!ZRx3kk!<YVZ+Q;2h{M}jqV|QDgMA@LQ9`Xop9ryJH^LJhiZs=v@@*Z=p;0;a?+(S=;%jtM<8vPm^P6L9ysamiTr3|+9ZU?{hrupH;_s${y@)A%YFA3%GQc*=O6E*d6Q#Y?T4f86~WUmp;^}5h9Z#1p<7SR@OFYWRoXg|fJgH#Nc*OtC=W&FR^|GTqIQ5?@X|6B1jG>vPIj`}MuOpz1+^r))!^uJB=?;b6)_R;b8)71hIOmU*0_Wx?uov(uX&IQu>LF7XHaOpIh(`j5z$6*ff@zm<>{YM;eIB?XNURY;bOaVV|A(?O?VRrMM!@mwx_17!R20{1~Zh40*2l^-k`p6_jAQ<Dr?EPuS`H(H)<u;Hf+1K39Qgd6q$Dz6sm8&!IDbL4zT7=5gibEwUx8+Fg#~XPP59j4vj}LK9{*#@=r`uA54xqBEkqIzfJ0NYJB9F4sC~bmv0!>08o}-bp#*)$jD@C`hB|96&Ic+}IgPa|XI=T@>J<^^@R(mh4U^f>z|0e~ad0?bE+cRBhcl4f}w$!%8zP9-`(1zI(YiY-=6cCjZ6dvg^=?+&&C%AIj#8r+Sfhg?(bZ&LGjooQ0=eF1&H^(-*z82}KyEOP$+3ta~m%EAfom*zv+z!3wj_D+K9x^H%S8!gYxMT9U+rcl~GG5^(avM-?HoShMO9Oh1q~VYt4Q&t=vT~Fh5MkZw;eEkM*-&>cft4nKm8ybHV^eZIPK96y8gg?Q&Uxu~R*IynoQ<|}8(P52DGWwvuzU_yn(~pA%7B$7QJ7w%1%~77JGyGiS?wO@b!oV{tIkthUq0^UNNl$SjB#2fq3&LCkEn*7`KPWzmrg?bCZ3#Cm1i15<7#~UR8uJiO6$X$f2S37poVIgc7`S$slVtvT?tkCn_ke3`cgMpGTmrJ^*6ZumDXK<vGLHJziOCm*MW9Mzq5N<A6m4m3+ShClW|=ddFHanS(gKZmIs%Wm$F3H)k%os?hL5&xR!MLKz*BZrdt9nIu#T;2qK}C<!}|OyvuBjK$RWsqV<OY9f9gS)~Z6XC9|=5(?;lO>#yHiN3Cm(G`E%47?wjIGUSjxgf8DJ({-i{hyL!NC8e!~NHaM6P>e(aj7Wojpj-3*BF0C|m&o8$u4?eLH3+`e{$7MOg?g;y-T8lz$t(VMX7c|QBwv7jKP?^HVfhSbe(lykK+OTqj^ReG3+Hlm$#aG2yh}o>Eee9^5PfHJshV}80#wUQ@Dn6Vw(3e*rN?B3M#^A|B~6iUMXa*Ku(o{GM)7o42aMdGNVoD}UB(ObC*G?g_$CPdy|$1<`ZY{#X(_6?<V#H{H8miO<f*ilOY)uUmM*eHddN8GC7q==a<un9Ir=Z$oB(b<0dC5;{o2KC);VrDl;h9($PKf2uD#`U)$L1{#~Qns*2(SwH=BW*allO@;3gX$nT^pqHeC1G09_0m|6pyk6NFq{`$|h$am{AgG@&IFPv6O7y(QP-cTekb+5eBHO(T;K>ou*M*9`JPvuXm(1AkXU%j*~Lwl%b)HrK)0O~->rX6h_($$D_fad624a7YNaBpcd_;F8uz)bGJ1Gjt|=?RY5m!FEYITBJ5aBA0icKolj>1TL+-fIdI(a?1LTTvFR5W+=5v4q?|Vp1skFE}kxQ8MU+f48&4OW4Q{*pDMBp$R6sxlE%<i#oQN?+?C`vt^i+kpYk4;ikG|Cu>J3Vs|VcE&T?DZ&duysn2hmU+q!ctxVzd`8rb_Z`eT9?>Tx@L#NG7@rujIB=}w-b>v^3n;X^u`@8}d^9V40ad#R|srL%UH2U<_lYZa}nC1L(^VK`FiISuF=iLw-O5oUP1eJu;@8yRMOq?L`5vNlCh+Dv|C^Z1}G;8|$f*w0+p!r;3G0X^+#gVmtPmY=#>e5$PvA?kNfMx6-L+r;xUtM^<UdJkopcUQgzhVyxM__g<dcX&}e+<V8BC<e!(6m*nwQ5cm2W)sq3dd4Aip1+{&JcyR@A2gGn(?rQlW8_;J1+_d{HqltQ3fA&yx~8KAT8dV}sczA(bVNtNs?DIMNdACs;<UP(i|8S)g;DCHCoodSd5Iq3UAm9Mbvr-N^<uhIl7XnR>sToU-Cs#tOFgY7tu#MIE{XJ$moh@m$aq;L)1-i`;`g$d56eNGDHphl+~>;jma{@Pg=l7q)Dm=7>(EZ^LaTH<&C^vhRZoI<{-QCKnnuANkFj1f(H24Bo`6JqMcYuz&$+Vn6jmys8^lH2&)f_Q@q^pLo7`D`=x#_l_dx2q$It`*7g?Xk2lpoo;azR#uIfA(#0zd80Jwqb*lng5-diZO2hovJF8Bdk659`#6VK(Oy6!U5m$VL|ZlE7hg$GG|9?F+^3@_y=Jb>qNEndaBc_+u=vxFK%7bHNt;cnK*moy(vXBxP5JnF|7d5qeT1`56s9C{a;rc-IYZlpDOj&^GlU9b>}vQ!+$a&vAgiF~fa1FRM=wT67jnxMipl`7U0f-<`wV90Ffb9!Fll5l(H_%kr#d%HkKY%}cSbm{|EtZNmih^3%3dXHl0D(|&+^CC4rGVL)kZ7JGzUZmvqUc+_7;N6r4R91xBQe7@bec;39qGBAOhx8t~_8INx_OykU(0YDI>*O=4he|*p{+C23zB@;^!F*dO(qF^Pwe>#?#Qypr4}3*k9;1gtaA<@M!+?K_L*`LL08%-`U+Wx)y3at!FI{}(E%9cY+Q9Yqz044t>aPrbOqZdgoO7x0$|W>Lw3qQeDA_LkIT;Qwg~zopybb-S{lt5Z3p$6>x}(m<#XCme@dY{X?<tl86zac2%;+`JVnjy?Za~Xiy67Nk933;DbaLXDoYctweLxIa6G$u#{BR?<tsmYHY2Zij8Lf$4E6x9sIbP$Otn<oAjDOZj^Us#fII}a3I^c&lgg5x%M$iF2{=HV(R$R|zT>^!+L_<M>3v>yE>k@hW@3qnr2Uj4{c#+Yu;$Lf}bq;(hV<3j2kPgfIwbCp?C_jd&fQ**>QeW~(4#_19?Q>Pq@is}y^CdQq5#pZwj9c+7uFEI65^v!$yoihPST4w2xB&9JAQ$H%oS92<TrkgDu1XPHADPjb_HlRGz{6=NPovqqjHd8T8q4Qt1pNCDi9v%T6AhF~&>9_RxP;L-SxM97F#Rg`XtNTX)a3L4>dfiqoLOsf1#JrD))q|Enb&I%zNS4TCZYf}wcIG`x&7}XMaMF*h<_L3n(8R8T%<&@*b7P*?}-%f?(sA4HXj6^&I6zJ2cI?opB6@@Cj+0p1E1cYFJLDd(|YPd3ur3+h(}}SJPn~YG?3F#fBq6}4;sdE!Mg`&21n8gi3@z^rpw6YH&BtOq#u`+Fm5k%_$OJ;2W10)kZn>JQlY!-!BzWlPJ5sTcR>+uhq}^SztlR~1pjx}LOMz_=+7Dp4EtO+NjN0&Ha#wL^_&dS%hFh{NfEs+A$pB3!h0^$(>y>A^4GeBGwE`Ar9aa#9Y)76DxQ_$d{DkEtT7aD8{TPM_=)wBG}aH?(O*VbU)gHi<%zY^wANUwSQYJR1$C;W(%<!ip3=+uP&a5$$5}l1>C_PHS>=`Glx@_~CHD2zUCFC=q`BUZ2^ub2^rYO;y&4lI<$;3uS|>qQ^w-ha8qTB&6h$69n?O&=Q@tc7(Tx>)Q%0k0gYAmgp99^Ei?aMe=kXOC&HJ?@|E6Cf<MTkp#N^R(hX>0R?jsYphcxHzl9zjMko)in9?T1QH01jfuFVTLFaL(b+z%4ILgyfCw_~D~MSlmfB85pCB;IHw;0h$-NwiOCxF$fs$wM==3eu=GZP)&E4&paTf8n^gf%EEKuB|7z9|nD)-ry5@hl3E*-SOOHz02z@4qvvs;;f1kv}W?Hb(T4h1>x{Jv8<04x31a-+G(=Y(#=*<Z&-R$^(?c7TRFI*#yZrxX-%lSv^E)zXqK$B1=86TNnQwvCpL@M+GOr+!?~<=Ls@7{S0MgZTV@(zO3m~JmDbG=5|b&mw(;I-aqp4Ff&mBzwa-EOEkIBZU~rU(FH>G#Pc?Zm^#xRy_^YInPqO}Pt-6DDTG_WuEj7XlX@ri^ojMyCxk|h0Hca9n&7^1KJtpida&ZMF?|Z!}4fLXXrY9s0)I+4M<D)v4*I)vtVFCwZ0>9I|a9**vs@&zzWh)nxiCjopZ~;tUA^yO{_&9%#X{*Y8ITY;j9VT!vCU6=ia1B`HDD42+mP;I(iCQy38qi4j9&EA#lXsTBm-m>!Of(jg_aijTJfL8;?xbBBfk}*@oOqm4r(<ZkKx0+({?atwBYEcCm;K%ynT{a}MfFSXJ>m!68~&YQfxR+-%}R1^YQg~;O1Eh_?W2pdoIjyyT#8152l_>?`1pvrN?!P-Zq!fK;;JH1%QMposH=TCn(pZD>|-^LDL1rCJQ|vGv(>?bej}e+S7{9lE&>*h1Cy_<mu5hkQ~@5lSu<GmI=ag$P-`D+g>(T>wIGn#Lj3^UEr^aK0K32Lbxkc!c{Ls=?<Qt>6=u6PX1xTu_6ex(61uk1d&|QpHaDV-T!>0@0%}H4G=fgkYT86sXd%a;Nn956)*E@T7F~Ptv1^^FFDQDLM8M{zrG;9PHtA40t*e2Ka83YeUC7dNBgm9tkSHsyH6%(``2^Wt0$uBkb`{WY6J3f2iYab+wYkO7VS1O!a$Y1rJ|MUt5L^NXE)N8M4Foqu0(3?K3`GJ=2ZGl?+#ZIwy$1v<5S$4JE|1A?3j~ityAs>Su>T<t8~}pT1HnZx`PFfaErH<fK(PO1?=T>E8W21i2%gVDT>u7~4+fhJ2Ac*33j>1<0fTi1SG5F#RR@C=1%ssrg9RXcAA+HdfvHvk0OOGSZNXsW(PqN7>M6blo;VB!TLT804gd@V06GHzO~GJagTcy!!AgL^3WCA%Npt$fB86((U>MWEV*DAR5TEB#yqqgSTh`&msKUj$7pLU0^qv>eE#6K?Kx!NLJuQ~BsGMJ*+wEzD{0Kbk!ce@VA)1{=YGWwN@$@rte~CV$&6bHySRIN$6tj$!1u8SKZX>5-yf<3cd!p%qhd+Ub4M>`vz(Wxv%?IFNKg9%9r014Y0`)Q!X)>7Z(-N56v$P7Da60ym;*O|~zanYwAZfB7Y1#r0zXA`pfrr$zTx-x?9YVKsHR^ge=R(rdL(&XG(yT|)L|AJ{i==6YWSNGfIc9y8L5TV7TO><89Sf3NZ`nbXvGkoju#~z7>@))gxT7`I($)ba+gr}sK$%Gy^nm=R`{WPZCH{}%KImFajdD~>r=iY{&`z+qBT#Q=pyIC3+`3g0!Z5$o)2O!LIP02B$Aor6`!yytH`p!?{LmBK#%FX@^bI2BV`9f@SMH+?xQ&+L29R@AmG}#}#wFzsE&`SRt(;=YBd;OxUc3HM36anBla#KH1YA#k;kxo2_Z^>et@)5^%-daU{@qpLmC&8Px?H>fCU>@r!87bR|7=%yy6r(Umjiwv&!+nU&c5!4o&xp})|{?K$11vEm+6jk^ry>3f4LgWt_wtW7-w|9a$&cftGUw<tao^%d&Y}hkdFjn@UuWXNgYTeRZs)k{9WJ|NGZUh6W}ou@Yo;y+xwxK81N_zc+>+xx?^0!G-LGg78@i|_semN<f{JykBrzBXq7v<pAVvBuGWS86TmnG!0e>;xQP}9JQ4#Qj{%SUfX7V0qZ8<%6xukThwGq+^`M7wpoccxge!2T=oRZ@@K5v@Oni|KLV4by4beZP%m}wto@OBnXMi4N$tr9g$Nos#pfSMA8R?=HqsIVd4A4UsTtx*Pin$EqaiE9wpoi<|cN~<$P#S9u=u4|b&MJ9_thhJXKJ}VeA}^o5@dA1|cvJrf?$jy4McOVnPKyWoYK&leITdUsQ-ckpUa+2I4c6z^!B9RDY|3+kt+`6DH@yx{qSsz|PVeRAN?uy-;>F|Xp7PG%TfQHBF7bm;q*(B=e1mp;@P(`ozLN`HKwf)^G>Ml<^Ld4}l2=umc;9GeZ>SFT=Ic0bk52XO>nw_|^Qk1tLwm$N9Zo-K3+jXtQBC91XL6HLV?<(0Z&HDEl21rD94KEwNqGom<Azj<3s3`&4<-DBX45I!j}q~W7H|fd$aPR6#-K#(2HJx_dnurO07}FkC=t(SqGqE78j2DzhED14^aRx}KB`{<RKJF(enU|GR@gTj9$g~({!b+$esqb*qb)494%a(>mpyB4p-AkuE+JD{P{kr^jq10;51FIOWiQ;&eWYMaou%3JM*w>aWc5Jp4X}^XraD)@($!i7P*1N1kf<k-#^>cUl5#yn^+dECA+W1KXy?^Ek`M{{S{EY)Ci5X3z`tuNRE$bIRde!ajSU6*5DN4F6zF^?(7yjwKS2|&!?8Dci^b&Iuqbh@vXp`*>};KI<$dHTG+}HITv6+RZnoEv)&zdGsvfqY5MAkvO)a_Jwp_Z?N=1`g7f@h15M2UmDOaeS6!X7Jy33k#UqA5HyQ06yx(jdK*AE!fU5NJnfm#23pclz~yiMH08_gZP#@yN~$PJNpUj-j=@!(0$7TmxIg7c7?<LF9o0Bs9)qM5<g)HB$ass$TRhG0GKa&$bS*oZ8_=TtKI7u5{Dq1M45_4FJK_u|k*FB#4BGSVV1AFc2{r*&Rk+T?Ylt=?$b;Vq_}-T~U>MgBJz{2jC|#rpR^%0LC_*)WjaXHv&z{XOZ}pXr}L?;yqaKVRwNU~~*Q!ZZvOV~my1U#%MIMGL)ZJ@qg9!D87wOKTe}pB=Zd7Gc#LS*S~8tzBX3;A&fU*VTHviPq1pvHtFo^$m!14}5Cv17BI=KnMFO@Pic&{9<VW+l>Ne^+w>nZVkNFX(3KKgv8e}A;~muNNTwpl13JVq#+8l_Cw|bTFJgZb9oSGtg!<1G)JJiRt%Ka7J;JLCy-Oa0;zRwAeOFnuXUTdtq0vvJ?Yl#dH1tkas&0U3q@N@&$*O(+&-XBw{(LY)Wx<I#$u)pu+iGedTS+Xt2vQWv8|3gv}!0Cm1VwFlD<|6BRIhiz-GMc)3FdVqck=oPfqQt6}7Xr&{o<9%pQiVxnTL#(EHmoE-K_Jz~&lYvj=cl4A=}u+X}EL57>MP*u(~Gp2IF(0c`ebe;BuxFm4rL+;RXmu|C3P|Njgdq-J+N0Gl867H_iHe8cicOjxO+fK7Wa!+gNzGMM6x_0y#2;b+hWRZ;c7u~s_J8t9LJ&oY2zhvnAOPzQG`ME}yKW_rmI0!C?dF?IU?ID7oZF#NyC9-Zy3|7GRwsLEf%x#fm)i=!v_F`V0Jy!9rX!*g{ckJ0bAr&i-unv3h|CtOKxaT(dnMP)pybMt8DRuICyD4&e}Y^W0Vhgz)*wfY$>d3+vC&v*`9;ElACPtgi~j4B)(&Mg--;nz^A-Jw)}Li-1{!?FJr&C*2hO}S}j^e>bf({t?tb1{_j>qM>x)iogcMh7eTq^^Z<Ux&e7E6sGJgy~|awpnshCu#`PNlxveRkg9U$3%{RzMHLyaO5l94Sjb4M_!bl^r}As$fuR4KzHG}QrI_I8Gfs`mDc%|Ne?1(BK10I&<6Wdf3Pyz&}wTI4B#W{AnOc%&w9d|cjrj!0L#;oyIO57Ze`fnr*zI@Lvu&cU_D5osKh0-H>KCg6jM`pZ{#k#=St}7?$Fsq(K2-QG3e}BsKA||v&%zgr=d`K1DzcXoxPpT(PDNqg^Sa0?h4<z5|uadKYZu9=yhSHXck(m4PktKpm5zlZ}d8+G2`;6yq!>aXQA>QgYRTi-lEo*x<vcRzdr#8)}zgS{F8(KM}MmEe?OU`uF?Aa|M&K~(EsTlk^HCrwa{QaT>zMN(<)3kqVpDciGe#VH&B5#=mk`xbJ76=_>~@#T)JK2!EnC-rC-r8$l0#Q*?P#?V#wJP$k~_3*^|iGUy-u|kh9hQ+iEl!MR|k8;%lfzF;R^&T3uXrGpTEBq${e@c<Ui6(1jz`Pa?q#6kVkIXdcL|%GQ;-TTTYMj|Gd41@KzyA}xtaPXtDOpvPnfis_Gf1#^8vN?^WIB8lI@HC)rnyhqRTGR*sraNvV=7kAW+@QN!i*K@f%3T$!IhXUG-b8B<Xfohc<UCX7ZxDecU1-Z|ma+cf55$-FyISkHxk*wwIvV<?oJbo`fNjjMzO=XCLNiX?B+RII8q5-L{S*47Ymps~3(r6EfsiXL%PUjo?E8OckxYsQhz}?&nZnmBtz`O0^c)ElB1nVBsCA3t3qOm%Jx@cRfr(c1@a#D8q&ZKgSLgWwct%P||($sq(xugHSdz%lVo#jPv2V`MM?*+&5f^?B$(jrPhohdsaf)>zmI!l{4fND^be&TjCj%T1E9HGJd9ym=+gQOUJFLjZJooTd;qVY1DrlC5_mA&x3XX$sjO}pg@os`#fT?yVSz>M0S2*}B%AzVd1a65U#!{q|ckV6=)4ZI2?wMj<tE@{U{q!OQn_P)k%If6IyOP(ae?Ik8xl%$+ZGV>>rpPtC)bU|v-9%)T$r4KETFq$fh=m*(GL*)Vukmu9~qy`lST-K*SI)Fy$Y}Bu9K+YvN^p|wZ;!=cVVY6bK#lGT7)(|!9Tb^#6d9U^2=Sa0IKu&$Mqpi1WL`A*}J(vK+sH8R2)>e&rXeOpS+}q7Tg=sF&{6H%8_Jg~EnQL%gF2DmgIe*W@BPf!`(Pf@OM^TD*@vj)_^|Xff&{94}i})diksxAH&`c==ntT==gvTTp1wKQLmryJi=)~NV(t##&ahB*`AAe2n=^KI^pldMGr)ei0qI<Ll_Id}G0r7SPnVzB|e!%2z_ruMhp3!oZR`F(91t5Ow2k+uGJcHYFFR*uA{O{i+Fa_MW$5SbS7tv{4@(w;gt5FUY@H6^JVj>GNBOA(s!J8s8hNAt2#>hUJh-{dNELfr`!Bz$6C=|*qZ9?y~GbhzSz|{|2OMm1ZI+K3_-nM~r@9I48Py;_8pXWu#3LQuTv;o!Dyp&Ik63cndlV8BEUBItJz^^g9yL`oa$iE@8!!T6sDIr&(telI=a6)QC@2EcpWDa!BJ~}{8Xe+0t^;`{uKa_geR{!^qrO<uC3^t|px)pCf7>_T*3f_!f2WhPTcjbCGBrf6wy@Wt%uIq5vbb9FqTJu05YwqI1BK!9w{t}g_4o>ZlQ~UU@9@|>u)lNtmh@$9DNhojP#CW;{4tp$Bs5xG?7>;Qvr$A%Psjq)pR+-{Wm+!r{(!nbw4ZWoDW$?Ka2%eSn!OapkxQO2cr||vY2tE_+!&`%$cv0{h9vf`NU4o%pJ6N9!fy);}M-<0J<PSdMTERCk=f=am#5}=E$1}WK{EJtL*LXE}tJj7PdPDfEH-~R}+mUt&|6^cY{A*ySpB3=`mfaPDaM=&t#MuC^%h5s9AUc-7_8p_Hi2nY)9>Oe{SI&}sTw7>%@HcG}+^B_uTlJIRUbz)KAv=RtWMS}685?|$%9#M-D~B}jDoIuEJNd$!EG2P8MZL#TgfdAHPAG-BuoUD5P$0b|2Tzuayi8K?PKnEBg!wi<<EMOs-}6xk@bB0=Q<Cr?9MMctb16x~6dfz@cm?*YM5$WCvt&JQfD1VWKEEkP`I%f4mb(&H{*n|LLo#X_NVURH9W|w(c9z0AQHnrU6oKR{YW{5vKanq7A*t#bO9MAZzIC&txBFejy2G;2U6!5hq1<w>^pk*Sp+HP+6Nsm?1Bs&74oc>S8=+?qYu#|2;)ZH(H&~mxep=b}&?2sbW^=7Hm20R8Tvd(XN-4V>^3ElZm-b$s+YNbYyCurzNfa#S6CEm#v>7x{X{e&~@YYVw%Og1^7i72Wl@0Qn{3;7krKZXV87*C8poB_y`CPt}Y|>iFNfT_>k*-ojMoQ`EwQ!b5CfO*7WRHj(=O^ItaJdHVzRQbYJ4b`t+sYGE#wboFQIrkx(#dl#LSA}D<ej%p*_*8~ydN}y*I!e4oiv-*T8ns%w6a%Qn|jr>w^vE0colT5_l2JE%7M%M?>F$OKpI{ZOvC0!^x8pwMlpHi_)A0^?+YI3Rp9wvCEn~+;}c$O<ZmcPd9C=p*HHpqUy0|9k)+;CN$stb4BlbM4DQH^tILL~%!aG|6jz-CSDzcb$dBF>L$AuBca_o0I_Pb4^tv;8KNzDh8Kbcnqp}UpoWm$ZVYJR+)V5*t7Go4AV>Ab2R6ApIn`4ygV6-b^)XQS@i(wY>V>WVQR&ro=KE*6$!)#^4tYyXQWwx7=!9GZ8%xY4XQ{uT&5^&Y{y=%x(t`*;O9r%Rn!JAz_p6>?pNH>(*xZ(Vz8^Pp9ATgIg^baKBwSjniD-cuS21E+ES5hC@*8^GTXX9LC<r-w?c4X;cWa}AZ?ImRIHDvL1Wb<`o^$leAEo6BFvON-6{{q?nL1O?1e`ylAtC{5@_8!$LvRhloX6-NQb-Jw4jnLQOkZj4KBMly>!M@aZE(MNBf@9<2oPZYQ_nMiXY7)M!F@V|+K<^8nI1*@%0IF{R-8X>p>p=T;p#B=re+evb25fK`tgs#Ium&tK7i{6PMh~z@eXvL&uu0tDUcMFF%4>rgxqtNfYsjR3tqoMgUDnSq5QE*X66$(MiRjySC6~DNCwsPyU)XqlY)xUl%kd+~geVI@<wig@?uSkIMdD!6Qb4?A(>j>M>X^(5l240DAx$Xd<+0R|qtZxLAT7p2^mRib)W`p2kRFMoE8mCI*(yySZmRM(ps}Koia+7E6pk7nE+aU$EaTFUN1ZSLGohgms^eE0U$Sa4si!HVn<j_dNg}H>0nAKHd8~qGUugmPQ|rrBZ7!GeTe+ZJ<g5;m6EI0Taoy|nzAUvEGS9Ng3@ay7t%*#wo-zrEH^mNP-(RxWrIU^BD>>%+$bGj|WBzM>pw`k?XZgVos5L+M*ZM%%9Wu+0kGqpc-$0Xx=mT2ihfU*J?i`;%46$kHQ~dq3Ve>+Cl!6Ed(mD-dU#aw|EsOlG&!&K;(g#w>51S^D?woc+q{8c_`TIorc<>pQ9d<GLMX)bB1!Ts@gFCwHa_HlW%y8M$XS7ZJIxq#~Ef>_}Tof5uMr&~;?Z9<)B)5XG>8Zc-7(K#s^*V3Vr+gA#>!HOKXGwt5)F|rdrKx3*0cdAndjs~L#Pbi;!?Zlr6nb6r>Jj}yf7iM?M_cJg?V=sDuh!D<wXhD?<T^s$>TtQN-^+IGD+@4jqoVJGS6Axj7g9>|BGFPvA{Er42mD-4@IBP2t1_L>OMgBsjro+6LYp4j##i|P--922j!MQnR}%3UFkDX@(MsxYUFpb`ptsA&0wmscIN8gz@#7s#^-Esmhg71=Qt9t?Sxl!<(Aq}_seijk3zVT?NaE-qJof)G5J^Ga6&-}f^sjY9W?5DB?^rR5Hn}WRMnfUxCqR^?piQtsLpX(1<q5VA``@}Ow(sLQB7qvR8d28{&{6xE{kwwark>Gp0go@(*SgbRTZHEMD^^6WBjT^3(U~uS8#lNXJk3FRyCU4erQ{m+mMhqKE@x}d{($W^+`=kyU(3PMEFp}i@FjgEq%Q!lS5n19+FL>yW#AR7C~IIsx7ZJ|-PXuvJCE%*GRLKqk*<ieb2X&0Yav-(hv=0|q9nb0EM>s5P24T%?=Hx6Fzq_G84UZY+;o%V6>9k>u7##>6*a5Nsrg)7En-pd6eqQmtwB2x+g&uD)z++5SW{Rk{RAC+3Gm*~lX6hE$ZAxJsrs|@i@xLfP$>;gO{cv$s6F{A+HKk&**cVm>Nsu#S6NM$AiFnn8a=@=^d7xbkM3Ctx?~0Eq}8ND)|vL&1lnV3(4N9}6rFVO=#tAt5w0S=axM82*Pqk5DO|)Y<r;1)w|7T*gbU{d?lwcy@OAg(Kh_aB<gX*L*oR~~cTPt60q(B@KUWKpPN$=!r{mVhLIfnR{{_g5mQ#>y{&zXs>N4r?hrf;puK}Xh=rY>l$G_GQNv#vycFk+0tO#Pd+wOWI5?iT2c0aVOT}RB2dTxUsJQ&_?u=zJG%#IiXtv3Xb0q<Q7v498DSU;p5s!%;pds_<nVWp%7VvXBQW~6Q9HDVn|c(c@_%x;oWTTK-_BYhElpzDj{dOuK1z#t)yq|{uMvcrHBrAt&9_PQ}FQ%kzSUvg5;19zB$f8Y?_M{lAR=`Kb0r7zu)zLH8BNCrtOx%dHO$R?@C<D@>o+ZLe3G{^)tSgc2|yBA@156BDpLlc4R3esZOqy;*d=IIi&XQ9DA&|1p`&sPys-Hz_sX!>Bka7x?3#q9z&wMZUeL0;|R@D-Or;<!xmIXJS9%PoBai8YlU?lT?ivgvJ?+$uV=6&7hL^s)6bu}YT6l3GT+V|ihRitG1QPODiZkaAU!b#5)8*|d+Q)-@Vm?<iX$xa3lD!&=HQ8z!4<uFSWMFxW?>qg|7)EmHE>Yl-QIZ#&~ZT!6#SHpdkfw!b)@-KU3ko(|eBT53yaoQ<Py)`1$KcVAjMDyYvXi|(Q1I)UOw|HeBNs38H$R(a`bm0{*9NHM&BTFWmXmXZIm_<UdA@eREL;Q03&T+I<Wji2ifG3_KNA<qhFZIEykN}#C#uvBzk%hN+`Lr--Cz1P_sQ`Z1k+fm2%b9Ft$9npsA4ql?`c!$pC(=fTWP);6eMSe|LVwj_{fdbMtkWtzM5=v_*vu5rEyh4Q3aF?WlJ0Zo~KFQ&>N=mn0Vz`z3ms`R&+(JI&=J8rLmw$3|xIfxv*sg&6x$t}v97paqiga6m+r4zy9jC4C60LUk=oj~#W(9<%1rpGtKt>uLC_rI>@@VT~yEXQA!}H(MFM)BiI`9*14a}#*fn{_lu#O@FD3F2eoFuTDa|QNsg}{Dp7B~QPxu1W+_FC*e6xhZ$aNJ*kwGtz+R8j`!NshoYDHa$j6#|2$MxdKC2(*@Ffja1Kd1>R1fW{9r*SLYPa6-Q+N8iNcgWL;AD`!GV%C?XOvM8jhj1Czk?LvN*N+C-mbI5xB5VDoehV0^{A$zz#+G^O&5VD?Lhb*DfAwScqkWn-)q$_m{X+SkXN>bsFw3I&Zf#L?jy<p%s?^$51_b|}hyBjFr-3|o2yY900(5>^Hxp7|5wWGMM5~YV=DD2`;4SPXIN+j7)D3NV++Sbx*Tgn-15m&PX+#fBHkk8s${$SfA6Oy<hlDMtC0OQ4h+siK7TqWr0c5>H^lfN9?4`k;jfq=#(lR4gP-sRnP-@2$kc^3s0a>_+<5cMOwdmuI4P58!h5Gng)i~CK&-E6$VFpcZlXl7SQ3j>f9oN7(Gq7CggZEB;nxrL(5g>BNBdQst`pfAESGt@?0tqRSaPr@~+Y*CUK5UIW8n$(ojl3fmSQ1(GX?BPXd`(hjWIVYT5h&-lyN_0?@(hAK7gI|>fX$SgF!>F;YCA<$+Hlp&Di^^Fj+R@nljc{Gm*eQMIve6)n>J-<8R=8nw(9NcM?l%r``#2|v9sNY5e!z>|<LD8nglbX|bX1<_xiUP-73JYBANO%txPwc<EnQ4*h<aYr?sFA8i+a9;%i0nyWfQri_2Lp1incViGh=@&uAnct3UpgdfV-jo!7Wh<JLu2cN5gnHD&!>X$Mdv1uhveyQ@`U=+8$v24g}CiM7v9T?I&qbVRL90h~Q@_gUVY;|BxDbMC$8xX$;NK!eU8l%PikmY5CSd(e}djMC@N8jco@==PYW-eQ4IVPzEvK!%_g<StO0iC-I?X1pR!5{@y~R%^G+s)JxOpb=xFq?38>Sy+FzvndoB3W*EW<msXRxELz!R*TDeL;6Odi8mK5|0{LZlAO(EPJAUadKm@JgelUmS0*j!|-XmrpnZKc`mWT4`OE9GW#k`^3Oa0P|)DZ8k9Pn<-D700)NQv*g<Zu-4Unm9lq|dk_RpT_&kzUaxI!~KuGu@y?9GfO{aT>wxX%Nq${_rjX_!SM7lr%z0QkXQRpJV_nl$o?vHqmZ5N9W`zMQR*&nw`^Yc}VT%+yY`{gihrZ;L+)Nm`CefNHgM2mXg1*Lfp)1a3kx$p*Dsa18OZH<vJh*`nl9R&Xs@#Zpd3;hr``?e(QdbwC)cn57E`pU5vhk*8zyJ*Y2_AbWz&SJ<-uFQa8H$df(l&lrG$=xf3?T?X?YVgKe;RHX8qj+F{FUm&`0eFWFOFYp->*eE`6M5NPi;wY`KcekAwphMYHuGQfYAErvu4lbzOI_F7vxYIX2j8M$NG<u6MJ)BJ`qpsq(qaXBIB<adc7Kl4i&05{kaQob}_kTiUb-|~6B#+P^x-{htIkS9Vg^%2J{Bq@I-Ibep%awe#OMADg^jD~htKv7Tv4<(%L$xFJc$pF|Qs8Mw(O1sk=orv*X&WTW$G6M=lD4TTW|3+4Q3T#kmwU6s#Z1D2(k6s7v;Vt2MpsEs-hBHz<%=!d+LkH+SdGM=+=@@sS-N=;9eC6Z%7*%ME42hoe-{lEy)~vK!o6s?xO5u7m`YvQ|tR%;=o}9^60kZeGp3BHRToeA${fx{#=dX{UhT?b^0{WnvB`aM^`O$qU1MM;Bbv=whe<=?KTgYO{r+P}#0Gf%l1zdS{jOsISvRO=q;c;R~3`)xelk)}bkvjAPicd{sWipxKU6mEyLOJNQmAhVU%I<f+T=Y5^d$4)KYfJCEg`C*C$~h?+m!+Cqn||Qdw1>OXd;Xpa@>uS`Kk_1;$yazD-e@80{302Kb~Co0@l2%okJ^IAf^ojrQ{3HRa%(HcwXHwcX+7t($DG)GO7C1tx&e!{$6bhC59Ao)8Mr^O`&kOQCa47&r2`mbgsqa9Fzl<Wr0g)0<9ZaHajM+YCh}Ob%5!-luVj<FmLX`XU^|gK<|}fKf04`F39hlQ>?BWCLo&{y2{MxENk>W}wE+Es-V#ZS>3)W3KZY^LVR@MnTEKS6R!eLF{T7lp9F}yFbc80|<A+XyAq&UIeapQqF=dA;>*=cV9-Gd4V1+vRVbgW9tNyR`I8HgkbiH<$qXXN1KsMj@Lt;~SbiBr6gufn##`N!?aEgcF{SZ`(%LT7eN5m<AJq}oPc+bvq9cLhTD|JTX@z1jVIE!$!zaB@VzaB?ijBF(G{pvsKaZK{Rh`LH5btR1Ya_ywQ;@^C|q(9pyI?)Q~2&=Dst(SghlQh(pXeHaK1?(tzAY8?6NrXknA$uUp(N4g2FAJAukONh0s}w;Q$ZC@$Im$w8t1oN?__ck)QF@6V>aTncrRR?3<=eQrJF*1Ez8yc5yd1^v_%$Daf%ktfHBgds6UoZuqzLDbDx6fBaX@+j{S$!x<@6^k*8_>5KUIMGR6u=x4nT1x)lklXf>uuZauXfF1HlIKk&Z{8OyB9Rg8oW7T`5bbtjjA8TrQb_(p20f=RaKt&$B3S?>SCw>**#8;tEudfmVd-0K@t9I3>|3o~L!ZD2?yklS4?OA!ti`QS5mh@1-OhM)^6E>ToU^$U-aV3f+wU<I6m51Tf8`KKv(jfNN@vezcSa)LOrw4zP!P^gjJy`Dvc@rmeP-uGmu+m(~AKHix=Fa0T;uuiMU^J1eCf-q$^nLtyy$?vd7Uw{?m;tH<4TGdJIgxIy-ft7{WnR$FgR?VN42DC_M)EWb;RI*>)DyIgqR&)g*cyMa+0Q_A~cCn&;3!2yR!IhfKlesE0K5yZz^d*=5~`C6)TD!c9nb}jIOQ^_8AFLyPKik5;CYJ$ufsHJtbR@QA=L$7HqU!++|t#0{|PnET-HPgb@U31t-<kfVIWlQA^RKQ)^Cnr&3{y<L6N4*(scY&(=kQ5IjqebvDyz>q_!((kX*R_?HtI2fBdeCC4L5tmVT>c8qhLLLHj`6QB?DsHQSx^&OxhFCY2)&8gnASbe2JX6!cc*oy+pUk?Dof#}Sy|W5TDeB3kHu^z%=H?3WIJuQ9kr=;##&<}KeMxNfT#2?py8tJ(=9;8TwABZ>=)SYY4C!>HNSPz#8z8gSV1{$31pQ%kWso#nnF|+paT97{-T>Ti(c21#v0c$ptzQiC}^o`)?E(U53(Lcakj0K;kH}a+X<;|mn5IvmiYF7pV%Wl3MO4*e{wgw4Q4&h@og{Nu@y+2@$?f6Voxhi^(+~c(7TjbS5tfxM$!V_b9v-Fl!cHzb&$L%y*qr<yU)LRkGP}v7Z=1-zNOf-n^Myl%1vXq9_`>#^n$Z;4o=L?*!V|!&4-XP9{|D60Ks}F#C<7JW&oC(=%t*cAUHTg1Dp^BGOgy}Tv~=pXf>{?4Y(<)LpN>9qhJu{Xh+_F_5`-?VgEaA0R352GHPilpt+@-rhx8LX)F(=jhvJ&vQGNQWEq4<L&5gLC6kQcF@ESk$%&}0gQT;5FJU@Nmg#8OqZ3dsrb(2}Rn=vhST|@!-K%-@j24AGFRPG)puEbKR;yScv{kU(6sg%oi`fv(3;N4s^E8RAQfHgxIa2dFX5)}ukac!dri1zhLa??#dX__aCPHbyV|Vy>yUHV>*6Z6r&Ssl^7e$9`+CS@J6n96tJ4EYpcLTOR0=_pAHSY;rRFoV;dd71PwVJ!7Biu#(!yVQKZnGtJi><huXpLQO>+3>ovMXV~x)gx+b0p{yJ7jb5e^&^(ns&hQ+b&CDoAs@&(Hpi%4<I$y0BAF;hmHjBdH{f}ET7i4q;O4dw3uFwUKeAMf8)VtsAp9r8+1iBisdim<o_(%no2fTzz-x_Q$J9`{J+-wYs5D8Lqe&LpW7|TzeUe9KQLyo{m?T~RIf>Ey(^RTq3qH~%*R75r?){8;ksTAYlLpVwam40fKq#0+juQwD>S(skjHifBJ&Xn&1(sDBpID>gn7KeUUN@ipsZcwcqqlU>=)W-!w6$U9qcnme}?owPAT*!NdHEV{;47LFCzCRA@^%}cO;?rfX{-wr+V+WK7GO|C?yCxFU_GZX%39QC9cCsxF}cW^gM!N^A`HRQS?kQA@}Pb_j@7tr_m$%ou11ndW(W)Y8(%FpGNa>Zv6s+zc$xGZns6Q57J&dO$R`Oe$R(>2uC1OO$Yd&WMXtWBG+3;8?7w^^b45)=Q>|g$yznpA(3)ePRUtF=*u!qZb~n?BX#7i<d8e?u{Ypj!=b@WaCi9Ga<ZP|LL!Gt7+k$y>2csqIVLw`gItw)a#6+sO#S45w3n^YNLEQTnJb^mcqxLtdF31VRH{oxDJW?rxuoWIl8P^*-6Cmuj%4Ja@+r4Py{?JMTtYtQPo)~Fb0Zk%_85YG^jOBxU71JMWCJeZ7@e29@IgU3uSuYXbI>&{4b5JI9%~DFt6e}915vfd@TWQjG%*X-bs>gpDG$|^porDH1x4sG+IOhh$#tm|)P(^0Ecr&KNIxAT;{p7++664zLbhrRIRN@NsX64LCP9BOJk-v1f!}x844Z7L?HfEQW+yGKUC}#s4-6iuli_*V+cN+^N>f-QnEQ^L0_CoSrkMgw(;J$msZExO)>jHx6UhMUo6u5=(^t5z6VYGNeyqJgU*kbt3t*Mk$w1vHi(s3NBl%zJ1<-vss^SHmtf!*ya`{3xS$h2ilr!GCX*U40wr$jWb{3T|5@L{KlZz)~T}o->GDvopiC?%3{D(`yLtPxMX75q??$IMVLc44^{cIztyEUPjNc@6G{8UK%5S{M5(x&jc8Ibfhk@Pd5R{lqMZvkb+)vb$8Tf5QVjRcp*1EFz(Lx<oH9D;jr2`&llPJ#w$oFI*aU<r_*Ap~hOK%jBA;Ox3zbx8i4GtL=zyfNOr=YQi3#$<KvuD!cztvNrby?4z9-hD|8wQ`Y?^K#11pF!wXqJEs7mci$oqtl$6c5rQ4#xrOJpQkaBn?9F8@VU|Sh32DiI-F+d30h+rXg~DP4O<3p6T`(^8t&+-^4G2pyy+YXg)eRBewDA?CAsBpYcT*@C#aSA0JmS=RbzL-zoD45bO&vU+d)Nq><FPTc<7!V_8KCM*uQT<17PSFL{b0xa~U}xb7if}K`DGCLu5Mgc!JcE5mH_TNP*b5tXoJ5sU`8GjF7y?&m}cK6y>{o2mbOn-{dVA=V5y|Kjh9(o%MxKIPo~Yq~Hvag%e2uW;m#)ptn27>nk!Owr9Z^Sc#KRp3xBSC*>9LIVqjj9CSrXz~@(^r`nVmrJhLpa|RvB`Jq0`=~rA|=W}OW#KVy%^K>b1!FU|ocXU1=;44X^ljS`fDP^_4)CLr^(54`=YBE4e$Oz2=LQ9JCe1-FkkvTLJ5b`ch(lG7@)%&rQ;bK~YGio!Ar`_oftWS*2qT`_bpL8#Mrx$6hKBwhyEQ>5ZeQnigzIBGuoI}fOFGbls+U1f{v@1+^T|J1so}AlF;F>Oy`@1dBPzSJ{rzDZPEFVEfjdJ&5m1lgcXC<uV7a*!F?i5JsfQ7m(&`^<3pA&4P>uHN!J=^Ar*b!){3wGab+FmHpIrhjpLzh;^BImaoa9h9Yb33IM?U3$;o>~jwpJlUkxQ)>6)>WHXJ*{CMpgJ=^TakuAIK6A8i7iakB2cZZ<%$i3)|wUjrqv4jQKs5S=?`jdZciX=gObCANL<v-O_zlCxuhKF5_1<9mp`yK$lkk9`={wU`<|xTLh50Iq4?`lamzzl^fe{YeNg=qy~kS1yQPUxOTO~|0%IA7DfJ%nLC^oVSR$C^EL@a|a}ugU_oxT`O4I3E`VJcT5>4fVG?G7{A>0MtAd&|2KKg=h(rAfGlO+eukqWe2n$s3w=s}rE7i9(VZzpo`82dn9NuF>ARha9<lvU#4yb}U}LiL%1>1ineeOX_ZOJAKO^N~#lpfw-sWKFHJK<>-64pevtJ+1xpnSNnu;qW3bzy7DmyXjyX2DdjI7_>w?*hb9vZmna#Kmx@84Ie@Fyn^Hj%6yD{v0WcRw1oWvm$y+uZ90yl8x`}ZrX3xoOmvtF(M!(6**OuzuJR!0$7OVzf2Aw@l70t!UX*GWdx0iqp}e-!Gx?28UUG5`1r6lmQW}AhX~eyt4yWk=-lU`XEZ|;rj^xn=(g=`WUK^og3Q0OmB#GpPfG7F2Oh>V|=cke%Mg59{d_dyzEJ?|oBo_+2ENn^>OzHp>@O=7C_RvDPO%pVf2Ez{ZghuY9OR1xtgMJ95UMQ5I_61FW8C+&DwA;Nyms}AJxKB8r8^Vp<Tps5(@lJOT(0o?%x~tL=N^T_z<RJjBAPS=g48}KZhsMB`g}NbD!PU1eE~ibmKVZ$agN6p%H7jAy^|3Qu>JsS3?j3pU;>#i@Qq7+58`zyF`-wlbC7jEK0PsJi&6b%)=v`{08>o=>rc@eEEO)#IvJe38U)@L#Wq;ed&Rf0PJjQ#(xhMeOTrLmf2YD!`<cZvs7fSe-Oyg=6O`!##jLYczT2;$yJ^X8?owThE!~gTNn|`M~^rZHLUhV;v*3H7TlU3KY)*i_+RO{Ict!m3rpj%O(2cVfxX)?PES93@1n%}tQITYM0Sq@B}jIkfKTjBAV_<c!e=)BO=>FogA%~mm6&M$2SKeVBI%i2RvSLfd?oG(}?pVy~+K~M7U`W;`<d3;NU@k8XuORWbOEf4yAU(#!4$qVW)sd1sGNLtAY>4)>3EDx!;hWlUhyK2p0s1R}<DR|z0gonY?B4B|08)}#EcMSaF;o4j;c%D8-T&3Fo#Y_C%ui~(zjO|xZ#GRv(e_h^j=WO4<`c<66ZU}jRUp<KJSCJfB2+mGt5P$cpI80}3-(Q!G=#2k*T*T(b_N#~#sx3bu%bWNiIk~CS;@0vRca>Q@NVf7wImA=NzfN}_bRoP)Q}Sue%lEZ{#L*^F3BIV6u9JScU&iYtnWN8TnI)3776$iOQZ`#1*<ih8C1lSWTP-7PmvpjYQq?X>P5>*xiJpQTUv0nh5I9h{4$h29d1&+L2dMA~)|w```Ly3fF}vNEkfV?Xzwummm49}(`8E7bZup(Hs1`^9IfiNx&`3Ua0M>kq4vM`M@Oa(fdgv)vSMRz)>bazr(C%1D`_a<bSC+v#Vk{1)lMpWMvOb5azNFK1k9LIPD}#JZj)gp@$z><VbFo~9^gSzmpru<wQP-5cQbK-`Y-E_l)|gEM6o-FfqCfjjXlZ#D?D|H_@g+dgUaiXCK+w<BCOlNzaVPD`4I$(!f#r+q0)9`|b5{M4)9NWG+B=-ggp*n-jCnZJ%0REx=B(C=-?N@v+`iySHkljRT<!z~HPqJeOxwb1Y$xxt-F(S@MCtz|?}E#U+HR?1JEW^^kx}5c`L+y8G*|Z9BspuJ%Wdl+FRUdjYAsD<r8K4G)^sS-jNr;ldRsH1bo~y)DRsRj(go_k4=)tY)1Gox+sS^U!$ug7`7qz3Gy=+_oYc`WQj~&rhVI#Z`q`prt$j%|tS=3*dej9vqNT<8H|akSM^D4b9)(Ky(faBJ`%>q{UXj@kfI6cU5O4cWa8kFQQy~E}1&H$mQgg9De*P#B!A$~<xO<>8j|mLs#ewnsec&rTA6Ue%11lw6V4ai+Y>+mn-*JH`*&g^t?gSz=P2fw72#nJ1fgU<L&{%f|O6&DNn7Kd#%jh0j33tLicAKrEn`whxFBtY(&_j7G%EhrCECyzMhn;{${>{4BC5x~tNad?=Br&?$&TDV@fYP=XUSN})v4zkyV`PAJ2KUyHLRM5#*t`5pU&9&w#=8NBD|H4>*RK4zR)Q+b$Svg=*OOnkx-8}or7xG4svy7&T#-+54W7u&xia_R5U7^@{2h(w%T!mAQYMM;9?Kx_pltD$%QJ7B7V~=RAg_)7=ry(kUIVLwaje(c4tPCW9B-7X=q+@Eyq#{H_q)4Df&X9hpZLbM@)1DZLwhJGTs$cOf7ZekmNBlfM7bvNo9m<@uD=#=BlHtDNyoUEy2;JeOAhDn7Fb1$1Kb>2=cd~gH`ax^!R|xX&Gm6j-4a*X9s8^Qgrk4-pIGo;_MfPvLqZyA#gH}{FQl^^4(TeBLOMyckT#Miqya~VMDYBOeB3D{8J7$^;v|8e=~iGN?F;mv<$=;PDG-PHyPv6p8&99ON>tAgl<yh82Swn0p*R-7iD8-&$KF^u9+8B*XbrmPKz1UF#AE7r?9r=;)YgZ}1yU;|)1-jlk~&jcLOOhbnw_iLfILU_d%dIkErA}g_c7Mh@2$74x5+x!mO_Va(U$g;mb9NWsU3kVK<G5+?+jRn5*(s+Ij(l$ggTs)>MTyJt2wjo<UD$qi|9G7px5Dq9&#&v!M%)lv>DH{5Z+*M_z=d+*nVy#3H7C9)Q9rEUWeQIO={>b(nP<PcKVHU*V)ovN66>eMMgqWjD`CeuNmMjOZve9Dgj55!4_)@`$6N{S$PE!a|ao4)@77^E?m~TiZa{Pg#u_L?OYeB;`+*aZipmyBlv+E%}3lAUhPJ4UpJILbiFvWYfTSaO*-I;&{CJ0M%pv#Xurb6N74t@i*j0NN@ETVWG~$OFcSDoqV0aTXu(40NA849a!2%t+i&sQPPngi)(tr}2M+89*T*ioruN2_btzmX$j&#es71T-w$fF$fv&1mb{|2Ome#8-A3R)YoosI)?9OU++n@!hyt~Nsg=<2!T^JR$2b9^iP$C=Rc~;STZ1G@*4trO1k{6>byenGJyQXnrh%P{fZt|W9az@%xd?`yQB`sy+7gUf>QAPfi8t|9YiTlC+G@;pChBj~*{Q`S*i=J`_UE*x;5EW<}x1m)$lIHRXl<;91!H;Nwq@rF@hPp_5>Hw3}PIgdRxk>Fb1;_`FYe(vZv>BjVp^$&4$rhlwmWx(dRoZ4<=&((M)muYP?Pu7&n;hnh%eV~O#1-X!t|ou!+VZ!qKc9jDe&OazTDL~Zy6sRY`(=VVE}PtMa>2!DTz3=t{;sxg_c8qs^su{!>A#86{@sQE__w$p?SWhG!rUC!#C`6XSXGxDK>x_b0rn$pjD2f$V20D%uX-J7c@0QvAjYb86tulpo`UL+*b=C(NixQINk^*-y;(pCTSCdKS0t%!5vODLmDcB{nu(vtO}L)*{7MFj1Dz(7cO^65m%_Xk3U;A%<iRqAo5@P9AV>H;dCKpCBoac<hz_LJx`tlrb$V^-S*#9bW(>s24$fzfxRT4xZCn!`MHK=Nomo(sQK*G1vX8SUaW*Z?xwJip>z7<ccXKVh#ck{z9%T9WE33-iT3bG21K6_(lEY?0$3)67TM2o&TJG3N&1{kInseYqC+IpG2qtf<Z>$=mU4AQNiL9aCw(hzIb@vraMh9D@g>4m##X8vsO%fhk2elEA?gUKNF)ikP(f*K--^RYH^BtIYEv7!wdb=-et{ZK;-Dh^)wQ})XHJ8T~c2!+k*U=Hs_-D7*reO)|2LhHdkXDZe^61z=VJ#Ub2EH#WvjcggY9Os>AOOpElLx!KT+YqmxUM5byDIdZ%S~UqxHQVHQ4iZiO>GWUvz}DaDpP(-N7?iay{j96k9{eD7N!u0f0e~BZnfXmbVb+4za=M5$qxD9PqZHZ$VflnV@mqLS?rP@Z=V+7KP}$>{%LP_|1dDcuj-f7)vc%Mt{oL{X#p}vC}5v^&#ZuVM=$-`RCQ>qr0k-fqN=CUK;4e2zKp64q4}1FR>Pt1ux@n3rcjKnqZjrIC$`(1(}i#amx-IZ;#j8IJkPb`9d00BbQ49~*AnK|0-Co=4^;JRRP`QI^<7kTYE*Rus=61dIuccV4^>?lDKQXLy~~|&=6-Y$sOpiZ>OH9HJxHw)*4ahaSctkscF;E4c>Bp}z}F{1H6KS+&%xLZRb9yTX^4F%=ONxV*<_hwpGh}sARk*{DQ-z5tKN`gx*b(LfnRGQRCSiORlSy9WBHs!psG_!7QQV-dAHQ$dD4jo$awxl)<E8!;5_n%(`Zgkpbb&g<51PRP}Q$c)%lsN1;@7uoEl|VLKpd=CEZIcNtFUoZ<9_+`hkq;?T3qYPyGPV_x9sIWs!foVR+ZSpZ50Q%KpP)|9E(cl%Q%-klv9T-U&(R%@grH<r`ipKH#O`CBX+gDEKSa3~uD~!MSujIGR=k`_ZStu9Pj<-a8j;>rL>(8{-{7T=T{fdlTqgZz>h=W>Y0^F*Whl5)>f~_I{=b-UXWFJ)}tZ=hc*fHc(O80yVRZy5sPsP!+$wO8kGE>_)#Ab09m2w1FlK_{}>eA-_vP)%<lvRb6WT6B&O$<v$f)wUDR&HzoaFFU708l+CWDiw-H~2a!AMhgGoNoB>8L1DtaO$@%uF)%}@|ty}4cx*fxaf6RI%97s+mmcMqd5jgByQs2^)h`qjYRPNe7IS8g$VM}E!a;giKsjk(RQdUTE!^@|E$Vs4E1=+wawE=P}^V^(S$1kP7h*XjUl1kF>9m&l<N-3T%b$Ot4;ifVcIkkfG%0W&ecac-c*cTtKwJmaL3dXJ2{+$z;avICZd956mx2D|G`tm@V#Pe+t|7aWdj_s0Ec1SAOap`ZTWSyOnn>hN+c3d0SAsuJCbSuQhbyQCxn`DKouhqAv*4xV2WXozxO(6__N9}Ay4Nb9AG*sK7GN+<KccM~npgI$~7%S?2v!?F24RZ%<ncHp$0sFVz0vF#+a=F|<SIM<^ZCq_P)Rl0vU1qnz#c>Dij=N|_++$l0$e$VrweEpzRx=Q8c>|>_Zr~%03DnjdfrdIG&`di8T4~up8x0KrnF4KK16#?IKr?9<XegxuwIww05#JA#=7UJFrGacbED*{qKow=(W6lgAW$qwdcN^%Cn@#K8Q2NTXq0b??KXtjNzKc&4>^6nlLCR{&DAa~gJpT<=D+)wT>^;yM&{{iz#8ZLDZGp_iF(&e^$yFfpb|CW%AafTa%tsVY!YEXfvhpPg=Ur5R7g2p4PM^XEea=;3hzihpPEChcV3Y2$(HYK6d$}xa<`%S!htVuvN)z}X4deUNUqY#;l%mek4#+$O$h`eOAaiH!L_Ku|_17IVOk-$*#id!6mzG&g+HBovuT7;hww~_V5h#m05WI1?fXmEPT?uXvWFGF?^CBSgE;orUxdoy?<}e`hNA7@h0W!}3GH-V=auvv&2<u(k-KU!Fyihj3ZnOkqs5`E^++o;~JyyhRvQOP&F#SZ^56}I;)pN;RAs6lvyJ~jBwXz+qr%iN2tce?C+1(gG{3v*{Av(nM)M~Dkrgzok5tRHvmt2<E0~v1nrLE1CYWArVu_6+tK}n^%<Q*L<ao`UE0E@uiVBxEyoq&~e@IdJ_ucp@zHKR7uY}#9M=~yiQM^r-BY6QH{$9h;>=vnQqS9F-()fxI&SLk#6=9Qk**LqK1SwNp#I(=;6de<WK3e?b9>!^pVKfKduT?<7t&lc!dTcN#eoi?-0`k`&pytV@#YA4n55u+EF{Hk_GR6zcu^lr!<?~d&89?5L)h4dtm>XZN=lS%><##g8i?*W@fg3U*Q&HdhJ)sQpc$eA?A8KrB;8AZ-yqJ7}_&D<P0^96Ed33BEDa^@a#CIxb)Byy%La%S?sL(arv#<YK6MiO8~F<?e>V8#ew#tOFs;%Tkj1!g34lOYWU!H9QoZCxGkd`a+qR<{wN@sQnv7C7df*hXN+j6h236$rE1z>IvrjQGHetH6w%z>Jx|jLyJ}a(`n+Ygq-n=o+Xmg#%SM82Eq>1ak7sKr(LYUUCt4f#bXH>9U(k+gu;uLk;TVvQk5P3JLiWWpj^$(Kaj?{r?gN`~h9@Qu+!@MQ}h0NzFGUC;tF~n<F1{KWK}_GMdZEQs|0(;DFoUfF!{D;{OI5P&>9;o?O(@@><JiN-d}PwIXV*vNqOQ+681j7_~KCJLy;2R~PF@U9B^9qb}F2x=nZLulj>t*Ih>XgQeD;mJcso0b-zmuC@-k*!se4jMVWqRR`N#?P5!`v3-Nu+MxMyC@F25ytW;3(XaK`dM{07fCGj8#sMFj;vi}Oo2JIP^L-Wvv{b^av5syYe8w19#2$9q)wd_Em`mVNxs3M6<+B5>n9Xx#AS%ltLCabSS4tnbqI%Tj*C-dJGh7<&=i;N*UuuM1*L-$N)7VxG*g|<?BP7P!$_a~*y_Q9`+DEd+y2xCl#Rxd2_V$C+w_l}#U6g!wAB*C#=MwQ17~p*_A1@F1-)wA4r0ck+F5-zgotNoI-l2VCzbFu+P57}^7uGUJsmzjIf|6TKNdZ|Yh3I3qhvBskxuvim9c`iwx7s$_LNRgY07wh%0PNc_4Mzq9kpbuJwCu#s3+;rA#6fkjgVMl$#KCQs0=7Z2*a}Hu^CX^45wb7%h4tho){-AuO@3e{`LSi<R~AR&>LW?37bS<Dk|KIUD(QY{tUpLM{Z2;f23e%5Wv4FHmO4V`BN<NODB>XRieUO$XaOv9I$MtE`w^9NUXIx#czl!TE*acGda3HdB&*BKFI-+egmIF~%Jp3;&f?<G6MI7Y>@0n4+i8H!rp7RPrR_rsvy_xnFA?i9?}@etb7%Fg$~iAaremxI#&+H#-suJTGfK$$C?nmVLbQOY(*mAG*SRa_;hNl?3-d<K$WJ*D^u9?SdM%sjr9{&!c}Q<G0h4B9(+@bF*5;(z2HL+5XVp=h56f0U7w|{Ag6r#gZl{~MkABBvP_J|KTP)`qK8xQ!*72aQA(BM90VO_>ELutOXnrZEDdYorE)}q}Ri&JC20rxXvoeNP$t)f!tGJ<j&xIwLL**`zAV8Nj6CFkoY}01+jebrGbt%o#!!$#m(lpCNGps%`V=NGUD}4)le8?rHE3PoJYk-;T%OAPv+|#Y*g>DxgbH^l(yC~({4H@F@$u9RmJRo-|cUuR!t3dGcMnLUyu<Ik;w^YaV_S;6pgKF;RhehcCKZy9H9~K2E6-9LeL;PMNf6I8OC#58(logVSIJc_&t<>SKq#4xjr`$^VaW$N8ahc1xWId;o1DsT1IIeiCnw~tIYfzhG9D?n+92Ya3R1b4Hz0A4v4=!$wt64H`Wf_5lx%ev!=WneTpS4oR<+70V<)mJ0yNx}5NIkbp;=1p6xBG^NxH(+TjflOhaMFE5%fJDH?IksWHY{#4D5EvT38nR3=xOh+P6V%)MrJ)gW-asXN-J=BR*J{BC?jv8;yi*Habp_Hg~8G(=p?=5xO9cf(J>wZ&9|F&N?h75^{8Ipeg8d2%py+!Zl&f?7Wvi~1^vsuey@=@$9<=R+2b{sLI2Au>u~g0uv-@XDkPhWjx!Ce2fKp3$l6<1ZGr_@;NKc0klX(-{A+m`kUx7QYH|+7wjs%mSI;Xi2}+Lr-n_~6i8aE@-gD8^&>ix7joiVn{I*Y50od?W?jm+uD!q|oB-#9s-qgq){;SuB|LjI~M~We}y8H2WuaTQN2$|3m(b)g)Lu{`RP3H#$pZVb(*K~gT-D~8}5758uF>>DjAU%HmB=*_z9D9uO!#mEAez<TN=ZAlT>VNebiN^6<)#diY?=@o4yi1qU5nV19|J7@Rg69zF=+8L!SFe$NkPXx99v`uLc(JzB!nGC3C5!mEjN)g~89uHaKbA6l5AN+I7(7Pe@Hu|L$M_EK=ihk;pW=0VgctJxp3Xn=2;R-Tco(<C&*k`M&c<gs0TkOa388D4%d_$!9hc5@R7TP<nNKHWBb}3j6eAbut~^4mJC36%IkjfzJX(m$Xj!hSRrpgN&==4abF?vU1W6o0JV(a<BtxKF$j<}BQY}KCX=17_*C>x{r6e-Wdn5I{dy>w(#uvR9-sD~7@!m~t>pkSM-fPZ)CG{vR{Z9GmN2)}ts3pyyA@l{!qn@;b+R;U71~uA<b3m`w#5k0i^J;jVXzI_eXo94pNcn)imj-lEy0c>5@&dye!`V)h&HR)601v!R%FE9(Mh<I}*tn^UB?t+T1QI>7R)J_Qr)9OU*3g`g7pb+4hG-Xgte?qmI!N~DFj=mnWUP*rjzH8(IzbZacs>Ipj?|&tLqFrP+5z~`kgn>7v{m1ytx!sNtr0J@PT;scGR6jgdHQLn_0l>J_!I3D-ECF%ffcnhmcdFv0X5Ya?6K1(>kL~A1sJ6TAwgc-9{GV<x~=}D0ix@gmTqWax}!Ddv9^Ik>yHJS$f5c*XV<l$g&kZ=4{}F6!6WoMFVYy^tvC3J-Ub!ik$f2I=?&?xF)~-r%XU2>XY`;v(H)vF_QtheYZ0BOm9)Rs!$kNu9Q+hh(?iqhXG+>fu3%aYY7bejpUP})DI>I=bk`51nHH8B&<tfYffSU-l1olYCfO$M%3KMR{*nxUoK*5*j3c3ZMc(Dzl8F~dE*>ETxucZjT2g~c0HCvDAwy*Z$C25f#P#$T33^Aa_#`Sxb-NVRThiQ;Knxd<%~n;eg62~KjH*J_jj#c_1>+6t4q?(70<*S#Y9(x{rMGYO4P^C6d#<ZpG9B!4X?0gp)3_>f#nqElt_jRVQ_1I=FkB^Xa8<a!E6EjHE>7%{(M5YsQFew#*|*dJ2Bx%qN?EKNC9qKMCG7iM-2(eH0@l51tPQ&d>;49Wj^jizG^c7(lzK^0T7)24?FV2aX>9M1olH%kic4A{O>K!Gb?;~e-KTYRk+#x7v2wS!zK<n|rvv1g_D4>BCX2PJ4A(Z&UK>hvtt^GLsASYEk`T(_wLIp#a+)v8Rz4$h_!#)^7pcpKB_GDPz>lkZhWGGgAje%E$*-{h39$ef!H9)9OsaEoY0plE(+gQl_hk>=KuurKcod`I$Z{WQhtWe_fdu>o`s5M6YsopE72*ghM49w=3g}qxkrwo>%XzTZG_Y57uvY@_1s?%>%>;Y30DI*}MJo-abF_@M&<UEu28UUcx^XvZg*tD{cc_8nqsG#MT1gajlY4NKVKgW9Zs}v`9C%svBIh^b7M6u)S}A~O9Z6tqq`Gwnxb};^`EOhp>Vnn>qPhpn^ryPXTEcHMuy|ILTKlzC2m*4uE)67i@Av^YTN)dSbSMmV1FEX|D7PwBGa9S97^~aGyC#KjY656G=G_HByyU)=fNM||fK_RnRtvgBqi8op;p8sTWKK+jxB_+M{?wW`P*Z*Y`pHL4r3=A0Qdea7AWcJ)wK^@+!L(af(<MEL(|f}?EIrq-65Q8nbELKAV>mUjzETLV(i!6->k3cMLIsfWo)v)jO`=2f7Cg&Vx-KWNcn^RWae){auwVs&7?pq+4S^UPfEay%7{h@W6M-0C0x{+RF%|(amH;u90x^~VF%|(a<^eIj1Y%4CVhjgj^Z{aY0Ae%*VpPJvf<TN6K#aIRh6g~1lStC7K#chqhhw`F9<K|;C<DaE3n}`p7LoXxh2LmGekf1)nw;SavYk&sl)*^yuOPo8NZ4ONddK++sBSl3;6;25H207@@*5;<d?3cVK#aUVj50usx<HIhK#bu)jQK!}Hm<Y4xWtoi7mp9~PlyA&hJWR$e46_p|C{lBu7sBgmv=Z5@;@=ah@}cWkydm|2Gb>g&{^3+(Q+D$`I3$z|Bq`YI)mi60uS)W(y;^5r?oG+D9FEoMN<WvNqMavrLj<otEaqI`jz)U8+bQ0m3JlfM!b_y4<Df(;-DT5#r6uxz@MNV@=!x28boJkDQ%`>G#hF31s6d*bfuQO3iWXN?|NtnXzVI?=yT0VUm-;|>1aBso8TNSAYl|ol7+{i9(G$DeuH}W07)|#_3#tw!GUSYS$7?1Z8XY0)@#6?6qXrq$*7Lsz(E^qy^ge>wVqvukAEV!9m#qZM|z>UXUj^R1q_-gXLYJP)NvZnVVVZsD-R5LDQ&9NK^vdor;eIed*L^Ou*Y!hIR?)dk7rK6D~y*Z*!JI!Z=-{yCX%G2c9PuM9A2e15~Dm4qX0k94187N^KbG8pO6bcub=pUtfaO&fGJETK-^7mIb|Or(q)&CF0*uXspS)wP-@y6iLe_|)(%T)TZ3q>{{8*B<4=_K0~mb94+#D2epqul6B}#j9Bki3XLQ}=qDQV8j7(=v>c(<*w}eZ(?cB&6<$mrm&vB1<mkaW(KpaUKct<`AB$ENLy+8meZIB~70U(pHIvoHYl>i{`!QZ6;rY1nyYwV3M!K!>5Ik1FM0vd8a<&@@}SZPNC=rS#&J#+{F@*Dt?9Xh`u0AwNnWG{dNl2=M%1fa;K*jyM4pEg-P27r7)dvq;)+i7+h<eUJInpT|qTP<D!k9{0~q4pU7q#t}axWu|hv^7(;Dw@yU2Y@67fZPBmZq=pM+`Z!mb$9V8pHuIVJ@vL&j5o{<d9`efm&L{fUs|i+2`e1jU>2OIzXS*A)L=)g9c-itgEi#GU?u4tjF7Uy59OU;Wj+_I!7GFHxL>dtR|<CI&|qJ>8XQGez4@Hn8^PtguH4OQ!t=ape9$Y$&%EN2%_}6ey>J=i6_iM?s2uQ0$t^EJ<9f9;o7YrJd0n)QH&oksGqkU_T1R?&bt>q1Hl}zXWz{A05!R!-4~hV#uaR#f0ZLr}O7#Is<+MJa?juPD7EK7>9n?hpNS^a`<lF_>&8H<2pfns{)B>PX5@RZW(jNe&69A>n0Hs*~rJ+EQ_5h`i0ZL^g59g2lYI|Ky1<#oX&yFke!Kz!~_M<W0hp!Cb#G0N{A=9&J1OvLcyte0h0Od|PjE4b~=jlxT4xoGrp!^JAoEo595@QR1@^FB1B<gTCK=}f6>T`f{B5kkPpcsm3gnk5VTVK-yltXZy_i?__`Wdx%QA`zGQd#MsMRa9sbk&u>`;{obl~Pq#NC!BW;kpc%zZ6<;35s^H9MiAmj?Pxm>F{wAfc;+p^?N}+w?WC*0TYzPpL!1mkP1K`+F7onqz`L**`zJN1NCK$R)MkmKw4=osjZ<9=AIOm>yjG+J+rKZTAU2E*cB?VD%4{3|E!f_^<N3-zqZhSQ=tELLjT<b^QDLWs|DRR3gEUG;C9)1S$ykg1?&^6Yt^hbg!VMcXy2IGPkI$PaJSvox%NVPIMa$Qfu?YY<q~y}o&INdS6g#Q>c`tZZ~r;~dw}0QppO2IVgJ}Mxg_?^OMGvosMj9}Tb*xsSvfiw<nM#$cxiAuj|nc|j=|CVVXzlx4z{Kj!TNMKSdG38R-(?q2yeR|-uvE5?|n+@6`-76K`P}Hp_<+Y)Z8miUA-za(5piuy=FAY>qK9A18JT&krsK2X_>c;R(dCCmG=Y(oczBy;7?s`|DDmlAC{kV4XV0205P{Tb^dK!_W_NPBFq0e>rS$h|M^O9AMPBd9@A&$Bf|wf<;=vrXJM|fRdD01iQ8$N-6QK8$Y}!t4Xj^axb+HrV;uv>?UTS$s}_>diiQ-lj3G75LfYxokO8_oWP;8OnWH^ImTJY2HJTzMN-l+Ll$9YHi2_yqkV=7S(kf70dLhQ)=jC{8ci<yA7pN$Y0%bH1D6Xjj;hHm$TZ;rTYlT2ctr3W?4cr@T?(S(DcR@S4!`jJh)y{4q#<AMo_0kruIrgclRb2@!<#KCYmsV4|L<)+OTlP|p*dvLuJ5Z9>rMq2`Y8E457K7RH8(<HB8|*K=w4clap6t?|atY4y4P;Sr6haQT$s$@CTD}ta@B`H3d)gclsSRqhBlhY9C)!zl#kd6}vIr$IQ5(nrt%~9+DGfD`RMu3eb&&#cQ*y`=$tY2hMy8@fx}!v@{aqp}{rD>tQ6dHPrZlufGSu?R3abKaZw_ql3Ju&B&T@dx$9UX2o3kbsZsk!VS?zNpTc9VY%YTOs@ep|t)qoBi|Gm)RAE*9*5*@m_A^z7bcVXQlvF>BA=H1}J8faVaM?-lJho4r9LAzw**Wix_@|3U2IcS$1d{XA|Q5gXJQtzz`i^E4bhEMV?{*4#Hj}7Ao+#XJ>2Kb|>q~)yg9w(D>;ED$HT)M%9je(Glq${$EV&pu==X67p(0$E8&$Ser*5+i|8a&dAi-J39=p=5hv%w*Yc%iP~UAl&2bUi@+&psgabPaNC1u}P$?0}{_r<3F<bX+1VSvGC0#gMsGpy3)KkK1Yzoab|#?|JR-&j2Pe1QS^q8geu=Bs8YJuu_)WvRETb;&8oaD>2oF;I^)7Lkns)OyFIYPNG~^=>egZ&t>I1E*-CSiMhK4xtLvtjy^;uY$YwX;WWe=Q6tMuCG-Vl)ZG+MM|&@{GHkYgYoA@v(ETwMh4Fd;4ZRckX*4`#T`Iw0)QDcu5Q?Vdv=N^2D=4YYxfpa)cWCJU=qX#mQ+AcR(9qeSp&Qahc*<zqOt0W6!{90FzU@D`6B_yjG;~pD=>D;NKzz^mr<)Jfqt$-=BM1LKe1*cl%Je^bmFIu@Di>s~f3fX<+PeNvTX+AG$p5v=A1nWH`J>v~%O9)gl18)YE4bNoT*HcSU#rQHa4*N;UgZC&dkNOlrLlcL9x>eB9nFVaD2E)V0ZOi~?`tCfUqhUH9q?E+`Bp0c7>mSyH@6#@sEM*vkz4YC{EF<}C|PBuq?O*1QfedD^C0K#zhI-~QrK@mZ6Pwka?3iaBp0ozCbKSD<t-bn0f=tJ&-<;9p0?h4+j>$@+ru>4Qo@s`gnzyO{jd~=*cHTCOna;8P&ulj;9$l}S2*d?I!;1$BtO={@CZGT0c|)+KjszSgr#7j<(h=oipSgJ0UweWzKoJ3Xo+mH4+p<XrpOjKE^9RrI4wfHMAnZ*&J57~Ao&~8z*H()YRPYT1xLiMtukM*y1c`h@N8?rJ+U5@tvP1^UO%-O^sAMnZ|psqV5z8^zM;B$flBH&%AwOKR69^Wivx@T-UB(}-IQtGmDu}~r1h?FjCY+^Ad|XyPdMBQ(o>2@-%)C~;G8r7_`RMp(REJ1>FFicquV@*e&_vkT9}SY2|9|}IWAvfdmCMnGjtDi6IAA;8lQ9OJ6u5%a3gixMPBe=xyj??B2STHJX3z;IkJHl$k)6?#_|g3!QV&&UMHz}3t!|PcqJd?{^05AVCyhcFXR}wH#r@Y?6eX7djTqUGWhumnLvHz8|o&%LOK6I9W@<w(n`p<ZZtq=(rDd6v-LEsRsUV(cj$^`1LGBgH?P9AtsxJ#w!GH5@|Cy!#v9oH8ISP?>myHMZ==&mTUsl~l7>i?s;JB3Ot~c7&6jY<yGTE@xrF-xv@OIfqy$%x3Y<r3^SjcRQ%D<_&>kFLhH{8Zfv{N2BHuE}VJ02n2Mj=ML<VA%XMlf1LC>R5?njxqAr;_~RGzcNHo5FZK^jl@k?%3|E1jWdbd0mmFI<}r^9VYu&FNh~tT`R_BepjOWMxfSz#C}+iX)C6`T+3*VvK~K=t4BUgrLYmAol{Y9x)3s4AC9Y0#OGMjz}RP`~ukeyTs)K5|1|mO&3Z+tY{Mc48+q^(s5<U284Z|b4e*qE7dr$G==BxPH%v)&p<klWgR_|Lm01O`wg-sInXsHC)bjkS!-}XZO)anD>u`D+($?8RGrLgfwI5oT)q#fn^YG_5x=*G3;6MOZ;wUV2WwN6s%a+B>Jwn*USQ@7U}j5TW?nCbgWgqO<}F^1O#cE?-IS7WDGK9^R0>+95#6PJn9{kl59s+F-Jvy{nwIiMw1@}MXRe6<K5hn-+z3qJTqJcA{(Nezesdx|<@fdoY3;v{TM4@$DWo|!(R9|_u<eXnyIs~i1lzG6LG6kojzU7?XYT6v_Ha2FYrYR@jhtc_M41LHKLAgEioej(zun`X?GR-ex8&J)ihrYH|HjmmnQ##7HyK$C-3btM06{I`&D5M;2MzVgsCa4QUhtWm37(cc!R@j-7%4M?lVwnFh_noLlZap|$q{TIae_7ZTCfW54t~gUgAp*v2=9F^iD>7A^LVc)kfJQ_g2|5dn(;O7GycPy1}@qx3A||PZ_EAnihJXzBmB^|{2WF$!jHe-D}E^}F=M?E1N_XKU{T&Qi+bD3BQm%_dj_{?L~y634epm`!4q;Kctth`|ByLeJQ?m~mabk&Y3enWn%+RE=q;3z-T^7*J^8bj2NZf?6j?#e0Tu8e<WEb<%maWaljR*=EX*7D5tRS$e3*ZRI@koHnFDn&m~U}2zRM-~9+Mv^&60>_@(WPwD3B_eH_31Ovs^*$-{VK}LRdrO9Ze~zVVW{)X~_i-nGa61piTw-Y(S2litXi5%#KS*3ra;7CN*7Uc>Ye()s2<mZi&os+hwymDkt1!dFCEzS{KxaKpgEEct<1O_VS4G!-d1$hg%g_!1B8Mmc-@N=PrlFxXgOgrO{n3iEeTsy2@VZVpym-kh3#wk4~{wI?*QSc<ZL)th$cV<vJGjaI`kl5%3s8HKX=Z2jy{BJIE<*DnDv%*`VcRv4+bG%_O5CI0wm7=_%*sQ`sY}<$`>I?K+weE;*Bw(t`3nNIMIjmkiGr=%f4EgU@I`IG>?l!Vx@LM<X-Gaz!1-8FU==)A3YaCsI+JLTQ1}s&gQc7kg)Qm3K%tc{_ENw^5IJt2D-o)aTxOOXAJ4yxvT!;!U^C-ZUB*`}qOB9!SU6|3fd2s6TsoOydYdJ8wFV^k(uxZx(O$=JOFRk}r9y_<^^PUwb<x;2n}g-dPFt?n+ux$wX--D;1S6st=Co_ixh6qq>AyH_2*~B$KU@w6;e=?TjR{+Y+!>{Mv=UlqBIxE)5@XnR%<r!3$kp9_jLPJ6C`sTsV^-f#i&Al6L~hq;%jN=@f_~GhI-&xkqvV+4tHV)s$|#zUP)`c{f(;IIy0ptest$_J)t_XU73Ykvc$6=|J6}gLNuAYfofS1D&j;b(ZD=4f<b%4gs^g&|`8>uffi|k>4yORANCnY9Grl)>{r+lplQ0dLusOyH=2ISxUa9Z}_5KgO)nRhxG?!&wAdVk-S)E@nmqo0Ax{1`0Ed$w{n0RLUaJdAhKvb?}_&I4rpg@p|<n}Y8|h!miJ2PdtPSPt$6Yp=y3rkvJGf56R6TDxKm08x5zue4SeQ5_wuOi&Y?t?Nio-3QoD-mxs-g{Zt-un9RheFAF`%=z{>MM3**BUmyhZ#J`GRwJFNaK(A6K>S`<(aN2^N$ttg4LsHD)ONRfMz9|T)mR!e!Ah=uPV)uq1FlG3qSwkF?@O1xb@0Ga0IHsaqN>m|qKGjxWd=!`7ogmQ?>$Sv-w#`824AJpvpTnk8;7K7a=0iRf0CPF)}Lg^mVJaS93YJ5!tDVs=ZD(ffmTHDHV?Fu6@Q0_x)UedjC0%G%^#gSbWCflqWeDf!<w<n0Q1+vi&;;}zupUWVp;D+zIz8cr9&|H7@^5`N_KsyAlqb|JeuU;N_IAp3HZy!z-d-F}?a|1f=2UdQwi<WVS?AAMD>Ob$zc@>+*{ID%t54(MixN2K6rgi0n0+tDrde{$WvUM)nMj$dlw*U99n=bZ=oC%w~{lM!^!EW2N0cWx;eiIP9L{~p-GoZ17Y(_G_YnwA>cIo_H9@*t3G;Df)Ps?#(ZOvtYWi@pPvT!$)$pxOI&v~UK=6z6<SFNx(tB6{yC6%n9d}>W)5;%DS#*^57ZnZSERn%fuSnFF>?Fp|mL7(dqJrB3EOMlkIdJYwJ9d7WxmenVkUZ2WKeF9H-A2WPiCd1Nn(VwNdZk7CSn8|elzl86&to2YYMR^-iVzoSjqK@XTWIa!l2}q?57$dNq6^|>ghL+yOd%=Dy_%csIg7uN)+)DDp7gy(U(uE7lWPVSgI43;tw{P!$3Yl2U4+%i-2j2Gba8G$yNK-$Ed`*KL7x6G?Ld4sfSDIGkVYbl^h?lDW>gBP~!cF9Jw~>yz1e8-7@fluDkU)6-DES<JG@O^)Ie5dIE`go<S1*tKh!1QZZLq>z!CvDp^^T2~`1vJf*6-y}3(nxcKYDpI;q$H`?{qbJfhz-C%*EYYVs37axV|0dI<^ku1Z;QVZdME8t_Xi^nc=gN@_CCZWC6*7v79B9=9XFdTM?OzHC_PkyTT^Q>e$;N9ha}|kxX)lrJu_s&0HBN=W0r3*D$u1M^G}k*HYF!m*(!i3~^Uvo;xYuxxI4SMadmESH%s}6t07YxoR5j@@pxVR3q$>R<>hW)z)F0gzYX`%4%r1<<~GvrlH6l)eFGceG;wfWUJ1V`S7Geb&#|GqnFW+k`WRth|E0)Z@N`G@*M5X1A(2*bPSx?EY79ha1z}^uk<&%u21QdC82|Gk>6W2+G3qB&l4!h*3m{gj_oJ(gG)vST>(1nYS0bWkzTvuoYc+Z+-@URbo;o4JI#aLHJ<Ap@OJkcGynR30V`?R+y"
_FONT_NAMES = ["serif", "serif_bold", "sans", "sans_bold"]


def _load_fonts():
    raw = zlib.decompress(base64.b85decode(_BLOB.encode("ascii")))
    pos = 0

    def take(fmt):
        nonlocal pos
        vals = struct.unpack_from(fmt, raw, pos)
        pos += struct.calcsize(fmt)
        return vals

    (n,) = take(">B")
    fonts = {}
    for i in range(n):
        upem, ascent, descent, ng = take(">HhhH")
        glyphs = {}
        for _ in range(ng):
            cp, adv, npoly = take(">HHB")
            polys = []
            for _ in range(npoly):
                (npts,) = take(">H")
                pts = []
                for _ in range(npts):
                    x, y = take(">hh")
                    pts.append((x, y))
                polys.append(pts)
            glyphs[cp] = (adv, polys)
        fonts[_FONT_NAMES[i]] = {
            "upem": upem, "ascent": ascent, "descent": descent,
            "glyphs": glyphs,
        }
    return fonts


FONTS = _load_fonts()

# ---------------------------------------------------------------- canvas
SCALE = 4                 # internal px per final px
W = 4096                  # internal width
H = 4096                  # internal height (full page)
OW, OH = W // SCALE, H // SCALE

PAPER = (248, 245, 236)
INK = (24, 24, 26)
RED = (176, 32, 44)
GRAY = (92, 92, 94)
DARKGRAY = (60, 60, 62)


class Canvas:
    def __init__(self, w, h, color):
        self.w, self.h = w, h
        self.r = bytearray([color[0]]) * (w * h)
        self.g = bytearray([color[1]]) * (w * h)
        self.b = bytearray([color[2]]) * (w * h)

    def fill_rect(self, x, y, w, h, color):
        x0, y0 = max(0, int(x)), max(0, int(y))
        x1, y1 = min(self.w, int(x + w)), min(self.h, int(y + h))
        if x1 <= x0 or y1 <= y0:
            return
        n = x1 - x0
        rr = bytes([color[0]]) * n
        gg = bytes([color[1]]) * n
        bb = bytes([color[2]]) * n
        for yy in range(y0, y1):
            i = yy * self.w + x0
            self.r[i:i + n] = rr
            self.g[i:i + n] = gg
            self.b[i:i + n] = bb

    def stamp(self, cov, cw, ch, ox, oy, color):
        """Blend a coverage bitmap (bytes 0..255) onto the canvas."""
        cr, cg, cb = color
        R, G, B, Wd = self.r, self.g, self.b, self.w
        for row in range(ch):
            yy = oy + row
            if yy < 0 or yy >= self.h:
                continue
            base = yy * Wd
            crow = row * cw
            for i in range(cw):
                c = cov[crow + i]
                if c:
                    xx = ox + i
                    if 0 <= xx < Wd:
                        idx = base + xx
                        ic = 255 - c
                        R[idx] = (R[idx] * ic + cr * c) // 255
                        G[idx] = (G[idx] * ic + cg * c) // 255
                        B[idx] = (B[idx] * ic + cb * c) // 255

    def blit(self, src, ox, oy):
        """Copy another canvas onto this one at (ox, oy), clipped."""
        x0, y0 = max(0, ox), max(0, oy)
        x1 = min(self.w, ox + src.w)
        y1 = min(self.h, oy + src.h)
        if x1 <= x0 or y1 <= y0:
            return
        n = x1 - x0
        sx = x0 - ox
        for yy in range(y0, y1):
            srow = (yy - oy) * src.w + sx
            drow = yy * self.w + x0
            self.r[drow:drow + n] = src.r[srow:srow + n]
            self.g[drow:drow + n] = src.g[srow:srow + n]
            self.b[drow:drow + n] = src.b[srow:srow + n]


# ------------------------------------------------------- polygon coverage
_SS = 4  # vertical sub-samples per pixel (x coverage is exact)


def rasterize(polys, w, h):
    """polys: list of point lists in buffer coords (floats, y down).
    Returns bytearray of coverage 0..255, w*h. Nonzero winding fill."""
    acc = [0.0] * (w * h)
    edges = []
    for poly in polys:
        n = len(poly)
        for i in range(n):
            x0, y0 = poly[i]
            x1, y1 = poly[(i + 1) % n]
            if y0 != y1:
                edges.append((x0, y0, x1, y1))
    if not edges:
        return bytearray(w * h)
    edges.sort(key=lambda e: min(e[1], e[3]))
    inv = 1.0 / _SS
    active = []
    ei = 0
    ne = len(edges)
    for row in range(h):
        base = row * w
        for s in range(_SS):
            yy = row + (s + 0.5) * inv
            while ei < ne and min(edges[ei][1], edges[ei][3]) <= yy:
                active.append(edges[ei])
                ei += 1
            active = [e for e in active if max(e[1], e[3]) > yy]
            if not active:
                continue
            events = []
            for (x0, y0, x1, y1) in active:
                if (y0 <= yy < y1) or (y1 <= yy < y0):
                    xint = x0 + (yy - y0) * (x1 - x0) / (y1 - y0)
                    events.append((xint, 1 if y1 > y0 else -1))
            if not events:
                continue
            events.sort(key=lambda ev: ev[0])
            wind = 0
            for i in range(len(events) - 1):
                wind += events[i][1]
                if wind != 0:
                    xa, xb = events[i][0], events[i + 1][0]
                    if xb > xa:
                        pxa = int(xa // 1)
                        pxb = int(xb // 1)
                        for px in range(pxa, pxb + 1):
                            lo = xa if xa > px else px
                            hi = xb if xb < px + 1 else px + 1
                            ov = hi - lo
                            if ov > 0 and 0 <= px < w:
                                acc[base + px] += ov * inv
    return bytearray(min(255, int(v * 255 + 0.5)) for v in acc)


def fill_polys(cv, polys, color):
    xs = [p[0] for poly in polys for p in poly]
    ys = [p[1] for poly in polys for p in poly]
    x0, y0 = int(min(xs) // 1), int(min(ys) // 1)
    x1, y1 = int(max(xs) // 1) + 1, int(max(ys) // 1) + 1
    w, h = x1 - x0, y1 - y0
    shifted = [[(x - x0, y - y0) for (x, y) in poly] for poly in polys]
    cov = rasterize(shifted, w, h)
    cv.stamp(cov, w, h, x0, y0, color)


def draw_rect(cv, x, y, w, h, color):
    cv.fill_rect(x, y, w, h, color)


def draw_line(cv, x0, y0, x1, y1, width, color):
    dx, dy = x1 - x0, y1 - y0
    ln = (dx * dx + dy * dy) ** 0.5 or 1.0
    nx, ny = -dy / ln * width / 2, dx / ln * width / 2
    fill_polys(cv, [[(x0 + nx, y0 + ny), (x1 + nx, y1 + ny),
                     (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)]], color)


def draw_polyline(cv, pts, width, color):
    for i in range(len(pts) - 1):
        draw_line(cv, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1],
                  width, color)


def draw_circle(cv, cx, cy, r, color, seg=44):
    import math
    pts = [(cx + r * math.cos(2 * math.pi * i / seg),
            cy + r * math.sin(2 * math.pi * i / seg)) for i in range(seg)]
    fill_polys(cv, [pts], color)


def draw_ellipse(cv, cx, cy, rx, ry, color, seg=40):
    import math
    pts = [(cx + rx * math.cos(2 * math.pi * i / seg),
            cy + ry * math.sin(2 * math.pi * i / seg)) for i in range(seg)]
    fill_polys(cv, [pts], color)


def fill_disc(cv, cx, cy, r, color):
    """Filled circle via per-row spans with vertical sub-sampling
    (much faster than the general polygon rasteriser for big discs)."""
    import math
    ss = 4
    y0 = int(math.floor(cy - r))
    y1 = int(math.ceil(cy + r))
    cr, cg, cb = color
    for yy in range(y0, y1):
        if yy < 0 or yy >= cv.h:
            continue
        acc = {}
        for s in range(ss):
            yc = yy + (s + 0.5) / ss
            dy = yc - cy
            if abs(dy) >= r:
                continue
            dx = math.sqrt(r * r - dy * dy)
            xa, xb = cx - dx, cx + dx
            pxa, pxb = int(xa // 1), int(xb // 1)
            for px in range(pxa, pxb + 1):
                lo = xa if xa > px else px
                hi = xb if xb < px + 1 else px + 1
                if hi > lo:
                    acc[px] = acc.get(px, 0.0) + (hi - lo) / ss
        if not acc:
            continue
        base = yy * cv.w
        for px, cov in acc.items():
            if 0 <= px < cv.w and cov > 0:
                c = int(cov * 255 + 0.5)
                if c > 255:
                    c = 255
                idx = base + px
                ic = 255 - c
                cv.r[idx] = (cv.r[idx] * ic + cr * c) // 255
                cv.g[idx] = (cv.g[idx] * ic + cg * c) // 255
                cv.b[idx] = (cv.b[idx] * ic + cb * c) // 255


def panel(w, h, color):
    """A fresh sub-canvas for one illustration panel; blit it onto the
    page so nothing can ever spill outside the panel's box."""
    return Canvas(int(w), int(h), color)


def rounded_rect_pts(x, y, w, h, r, seg=6):
    import math
    pts = []
    for (cx, cy, a0) in ((x + w - r, y + r, -90), (x + w - r, y + h - r, 0),
                         (x + r, y + h - r, 90), (x + r, y + r, 180)):
        for i in range(seg + 1):
            a = math.radians(a0 + 90 * i / seg)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


# ---------------------------------------------------------------- text
_glyph_cache = {}


def _glyph_bitmap(font, ch, size):
    key = (font, int(size * 4), ch)
    got = _glyph_cache.get(key)
    if got is not None:
        return got
    f = FONTS[font]
    scale = size / f["upem"]
    adv, polys = f["glyphs"].get(ord(ch), (0, []))
    adv_px = adv * scale
    if not polys:
        out = (None, 0, 0, 0, 0, adv_px)
        _glyph_cache[key] = out
        return out
    pts_all = [(x * scale, -y * scale) for poly in polys for (x, y) in poly]
    minx = min(p[0] for p in pts_all)
    maxx = max(p[0] for p in pts_all)
    miny = min(p[1] for p in pts_all)
    maxy = max(p[1] for p in pts_all)
    ox, oy = int(minx // 1), int(miny // 1)
    w = int(maxx // 1) + 1 - ox
    h = int(maxy // 1) + 1 - oy
    shifted = [[(x * scale - ox, -y * scale - oy) for (x, y) in poly]
               for poly in polys]
    cov = rasterize(shifted, w, h)
    out = (cov, w, h, ox, oy, adv_px)
    _glyph_cache[key] = out
    return out


def text_width(font, text, size, tracking=0.0):
    f = FONTS[font]
    scale = size / f["upem"]
    total = 0.0
    for ch in text:
        g = f["glyphs"].get(ord(ch))
        total += (g[0] if g else 0) * scale
    if len(text) > 1:
        total += tracking * (len(text) - 1)
    return total


def draw_text(cv, x, ybase, text, font, size, color, tracking=0.0,
              align="l"):
    w = text_width(font, text, size, tracking)
    if align == "c":
        x = x - w / 2
    elif align == "r":
        x = x - w
    pen = x
    for ch in text:
        cov, gw, gh, ox, oy, adv = _glyph_bitmap(font, ch, size)
        if cov is not None:
            cv.stamp(cov, gw, gh, int(round(pen)) + ox,
                     int(round(ybase)) + oy, color)
        pen += adv + tracking
    return w


def wrap_text(font, text, size, maxw, tracking=0.0):
    words = text.split(" ")
    lines = []
    cur = ""
    for wd in words:
        trial = wd if not cur else cur + " " + wd
        if text_width(font, trial, size, tracking) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


# ------------------------------------------------------------- downscale
def downscale(cv):
    planes = []
    for plane in (cv.r, cv.g, cv.b):
        out = bytearray(OW * OH)
        for by in range(OH):
            rows = []
            for r in range(SCALE):
                s = (SCALE * by + r) * W
                rows.append(plane[s:s + W])
            colsum = list(map(sum, zip(*rows)))
            vals = map(sum, zip(colsum[0::4], colsum[1::4],
                                colsum[2::4], colsum[3::4]))
            out[by * OW:(by + 1) * OW] = bytes(v >> 4 for v in vals)
        planes.append(out)
    return planes


# ------------------------------------------------------------------ PNG
def _filter_row(kind, row, prev):
    if kind == 0:
        return bytes(row)
    out = bytearray(len(row))
    if kind == 1:
        for i in range(len(row)):
            left = row[i - 3] if i >= 3 else 0
            out[i] = (row[i] - left) & 0xFF
    else:  # 2 = Up
        for i in range(len(row)):
            out[i] = (row[i] - prev[i]) & 0xFF
    return bytes(out)


def encode_png(planes):
    raw = bytearray()
    prev = bytes(OW * 3)
    for y in range(OH):
        row = bytearray(OW * 3)
        for x in range(OW):
            i = y * OW + x
            row[3 * x] = planes[0][i]
            row[3 * x + 1] = planes[1][i]
            row[3 * x + 2] = planes[2][i]
        best, bestscore = None, None
        for kind in (0, 1, 2):
            f = _filter_row(kind, row, prev)
            score = sum(b if b < 128 else 256 - b for b in f)
            if bestscore is None or score < bestscore:
                best, bestscore = (kind, f), score
        raw.append(best[0])
        raw += best[1]
        prev = bytes(row)

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", OW, OH, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    return png




# --------------------------------------------------------------- layout
# Geometry below is written in final pixels (the 1024x1024 page) and
# scaled by S = SCALE at draw time. Font sizes are final-pixel em sizes.
S = SCALE
M = 24                    # page margin (final px)
CW = 1024 - 2 * M         # content width = 976
CARD = (252, 250, 243)    # card face, slightly lighter than the paper
HAIR = (120, 118, 112)

REGIONS = {}
PROBLEMS = []


def dtxt(cv, x, ybase, text, font, size, color, tracking=0.0,
         align="l"):
    """draw_text in final-pixel units; (x, ybase) is the baseline."""
    return draw_text(cv, x * S, ybase * S, text, font, size * S, color,
                     tracking * S, align)


def twidth(font, text, size, tracking=0.0):
    return text_width(font, text, size * S, tracking * S) / S


def wrap2(text, font, size, w_first, w_rest, tracking=0.0):
    """Wrap so line 1 fits w_first and the rest fit w_rest."""
    words = text.split(" ")
    lines = []
    cur = ""
    limit = w_first
    for wd in words:
        trial = wd if not cur else cur + " " + wd
        if twidth(font, trial, size, tracking) <= limit or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
            limit = w_rest
    if cur:
        lines.append(cur)
    return lines


def check_fit(name, lines, want):
    if len(lines) != want:
        PROBLEMS.append(f"{name}: {len(lines)} lines, want {want}: "
                        + " / ".join(lines))


# ------------------------------------------------------------- content
CHIPS = ["EUROPE 9", "ASIA 7", "MIDDLE EAST 5", "AMERICAS 9",
         "WORLDWIDE 10"]

# Top stories: (number, region, headline, summary incl. source suffix)
TOP = [
    (2, "EUROPE — UKRAINE",
     "Russian Strike Hits Kyiv Shopping Centre",
     "At least four killed in the Obolon district. · Reuters"),
    (3, "EUROPE — UKRAINE",
     "Strikes Kill 24; German Embassy Hit",
     "German embassy damaged; Berlin summons envoy. · SCMP"),
    (4, "ASIA — NEPAL",
     "Nepal Declares 3,915 Flood-Missing Dead",
     "Toll from August floods rises to 5,366. · AP"),
    (5, "WORLDWIDE — CLIMATE",
     "Strongest El Nino on Record to Persist",
     "November heat +2.05°C over pre-industrial. · WMO"),
    (6, "WORLDWIDE — MARKETS",
     "Bitcoin Plunges 14% to Below $55,000",
     "Encryption fears hit crypto stocks hard. · Bloomberg"),
    (7, "AMERICAS — UNITED STATES",
     "Nvidia Chief Grilled in Senate on China",
     "Huang testifies on chip sales; stock -1%. · Reuters"),
    (8, "MIDDLE EAST — ISRAEL",
     "Eisenkot Moves to Oust Netanyahu",
     "Allies defy Bennett over Arab parties. · SCMP"),
]

LEAD_HEAD = "Tanker Burns After Hitting Sea Mine"
LEAD_SUM = ("An oil tanker exploded and caught fire leaving the Strait "
            "of Hormuz by the southern route. · Reuters")

# Compact stories: (number, headline, one-line summary incl. source)
COMPACT = [
    (9, "Denmark, France in Nuclear Deterrence Pact",
     "Cites Russian sabotage. · Just Sec."),
    (10, "Nobel Peace Panel Chief Removed by Labour Party",
     "Trump cheered it. · SCMP"),
    (11, "India Upper House Backs Bigger Parliament, 177-65",
     "Bills redraw the map. · W.M. News"),
    (12, "Japan on Alert After China Air Patrols",
     "Jets scrambled Dec. 2. · Reuters"),
    (13, "Kim Jong Un Tours Tianjin Planning Exhibition",
     "Russia denies rift reports. · Jiji"),
    (14, "Putin Warns Armenia: EU or Russian Bloc, Not Both",
     "Putin warns Pashinyan. · NHK"),
    (15, "NATO Ministers Confirm Stronger Deterrence",
     "Threat from Russia cited. · Jiji"),
    (16, "Poland Aims for Army of 500,000 Soldiers",
     "Plans missile intercepts. · Izvestia"),
    (17, "Venezuela's Gonzalez to Return From Exile",
     "Back after two years away. · SCMP"),
    (18, "Senate Unanimously Backs More Epstein File Releases",
     "Trump signature unclear. · CNN"),
    (19, "Trump Signs Sweeping Infrastructure Permitting Law",
     "Speeds building permits. · Reuters"),
    (20, "Trump Denies Plan to Sack Defence Chief Hegseth",
     "Denies sacking reports. · SCMP"),
    (21, "Houthi Missile Debris Hits Riyadh Tower, 4 Hurt",
     "Tower hit in Olaya area. · Al Jazeera"),
    (22, "US Moves to Cut Off Pakistan Bank's UAE Branches",
     "Iran evasion alleged. · Just Sec."),
    (23, "Army Review Clears Effort in Kuwait Drone Attack",
     "Radar missed drone; six died. · AP"),
    (24, "Prabowo Defends Plan to Shrink State Firms to 70",
     "1,000 firms to be 70. · Reuters"),
    (25, "Iraq Weighs Suspending OPEC Membership",
     "Saudi row over 2027 output. · Jiji"),
    (26, "Cybersecurity Shares Soar on NSA Quantum Warning",
     "Palo Alto up 14%. · Investopedia"),
    (27, "Google Launches Gemini 4 Live, Three Times Faster",
     "Real-time AI upgrade. · M. Briefing"),
    (28, "EU Accuses Meta of Failing to Stop Scam Ads",
     "Users exposed, EU says. · SCMP"),
    (29, "Stocks Little Changed; Gold Up 2.4% to $3,765",
     "Gold rose 2.4%. · Investopedia"),
    (30, "Anthropic Jumps 8% as Salesforce Slides 9%",
     "Anthropic +8%. · Investopedia"),
    (31, "Hong Kong Now No. 2 for Mainland Chinese Investment",
     "Second only to Singapore. · SCMP"),
    (32, "Canada Takes Export-Permit System Offline",
     "AI-driven attack. · M. Briefing"),
    (33, "UK to Ban Ransom Payments by Public Bodies",
     "Public bodies covered. · W.M. News"),
    (34, "Farm Output Up 62% Since 2000, Hunger Persists",
     "645 million still hungry. · FAO"),
    (35, "Vatican Panel: Church ‘Gaslighted’ Abuse Victims",
     "Panel criticises response. · SCMP"),
    (36, "Nagasaki Pilgrimage Takes Madonna Statue to UN",
     "First US trip in 16 years. · Jiji"),
    (37, "US Asian Museum Feasible at $324 Million",
     "Washington site studied. · SCMP"),
    (38, "Giant Wildlife Crossing Opens in California",
     "Among world's largest. · NHK"),
    (39, "Bad Bunny Tops Spotify Wrapped for Fifth Time",
     "Most-streamed, fifth year. · Spotify"),
    (40, "Bolivia's Elderly Scour Rubbish to Survive",
     "Women pick waste to live. · SCMP"),
]

NUMBERS = [
    ("3,915", "NEPAL FLOOD DEAD"),
    ("24", "KILLED IN UKRAINE"),
    ("-14%", "BITCOIN 1-DAY FALL"),
    ("+2.05°C", "NOV. HEAT ANOMALY"),
    ("645M", "PEOPLE STILL HUNGRY"),
    ("500,000", "POLAND ARMY GOAL"),
]


# --------------------------------------------------------- illustrations
# Every illustration is first drawn on a private panel canvas (internal
# pixels, local coordinates) and only then blitted onto the page, which
# guarantees the artwork stays inside its own box.
SKY = (213, 231, 240)
SEA = (43, 102, 134)
SEA_D = (33, 82, 110)
HULL = (28, 32, 38)
RUST = (158, 74, 44)
TEAL = (52, 110, 104)
OCHRE = (186, 138, 52)
WHITE = (240, 240, 238)
SMOKE = (148, 152, 155)


def _burst(cv, ex, ey, r1, r2):
    import math
    star, star2 = [], []
    for i in range(12):
        a = math.pi * i / 6
        rad = r1 if i % 2 == 0 else r1 * 0.42
        star.append((ex + rad * math.cos(a), ey + rad * math.sin(a)))
        a2 = a + 0.26
        rad2 = r2 if i % 2 == 0 else r2 * 0.44
        star2.append((ex + rad2 * math.cos(a2), ey + rad2 * math.sin(a2)))
    fill_polys(cv, [star], (224, 122, 42))
    fill_polys(cv, [star2], (246, 183, 66))


def ill_tanker(w, h):
    import math
    p = panel(w, h, SKY)
    sea_y = int(h * 0.58)
    draw_rect(p, 0, sea_y, w, h - sea_y, SEA)
    fill_disc(p, w - 130, 84, 46, (246, 214, 120))
    for k in range(3):
        wy = sea_y + 30 + k * 46
        pts = [(20 + j * 48, wy + 7 * math.sin(j * 1.3 + k * 2.1))
               for j in range(int(w / 48))]
        draw_polyline(p, pts, 4, SEA_D)
    hx0, hx1 = 90, w - 60
    deck_y = sea_y + 30
    fill_polys(p, [[(hx0, deck_y), (hx1, deck_y), (hx1 + 26, deck_y + 44),
                    (hx1 - 44, deck_y + 106), (hx0 + 28, deck_y + 106)]],
               HULL)
    draw_rect(p, hx0 + 26, deck_y + 72, hx1 - hx0 - 66, 34, (150, 40, 40))
    cw_, ch_ = 78, 36
    for r, cols in enumerate(((RUST, TEAL, OCHRE), (TEAL, OCHRE, RUST))):
        for ci, col in enumerate(cols):
            draw_rect(p, hx0 + 56 + ci * (cw_ + 5),
                      deck_y - 8 - (r + 1) * (ch_ + 4), cw_, ch_, col)
    sx = hx1 - 158
    draw_rect(p, sx, deck_y - 116, 100, 108, WHITE)
    for r in range(3):
        for ci in range(3):
            draw_rect(p, sx + 12 + ci * 30, deck_y - 104 + r * 30,
                      19, 15, (70, 96, 120))
    draw_rect(p, sx + 32, deck_y - 160, 36, 44, HULL)
    draw_rect(p, sx + 32, deck_y - 160, 36, 13, RED)
    _burst(p, hx1 - 16, deck_y + 44, 74, 44)
    for (dx, dy, r) in ((-52, -84, 26), (-24, -118, 34), (8, -152, 42)):
        fill_disc(p, hx1 - 16 + dx, deck_y + 44 + dy, r, SMOKE)
    mx, my = 130, sea_y + 168
    for i in range(8):
        a = math.pi * i / 4
        draw_line(p, mx, my, mx + 38 * math.cos(a), my + 38 * math.sin(a),
                  6, HULL)
    fill_disc(p, mx, my, 25, HULL)
    return p


def ill_kyiv(w, h):
    p = panel(w, h, (198, 214, 226))
    # skyline silhouettes
    blocks = [(0, 120, 52), (58, 88, 44), (108, 140, 60), (174, 96, 40),
              (220, 128, 54), (280, 84, 46), (330, 118, 54)]
    for (bx, bh, bw) in blocks:
        draw_rect(p, bx, h - bh, bw, bh, (52, 60, 72))
    for (bx, bh, bw) in blocks:
        for wy in range(h - bh + 14, h - 16, 24):
            for wx in range(bx + 8, bx + bw - 10, 18):
                if (wx * 7 + wy * 13) % 5 < 2:
                    draw_rect(p, wx, wy, 8, 10, (240, 205, 110))
    draw_rect(p, 0, h - 10, w, 10, (40, 46, 56))
    _burst(p, 268, h - 150, 62, 38)
    for (dx, dy, r) in ((-30, -64, 22), (2, -92, 30), (36, -112, 36)):
        fill_disc(p, 268 + dx, h - 150 + dy, r, SMOKE)
    return p


def ill_embassy(w, h):
    p = panel(w, h, SKY)
    draw_rect(p, 0, h - 26, w, 26, (104, 116, 104))
    bx, by, bw, bh = 62, 66, 260, h - 92
    draw_rect(p, bx, by, bw, bh, (228, 222, 205))
    draw_rect(p, bx - 14, by - 18, bw + 28, 18, (120, 96, 70))
    for i in range(5):
        cxp = bx + 22 + i * 52
        draw_rect(p, cxp, by + 14, 20, bh - 40, (196, 188, 168))
        draw_rect(p, cxp - 4, by + 8, 28, 8, (120, 96, 70))
    draw_rect(p, bx + bw // 2 - 17, by + bh - 62, 34, 62, (88, 62, 44))
    for i in range(2):
        for j in range(2):
            draw_rect(p, bx + 34 + j * 96, by + 26 + i * 44, 26, 30,
                      (96, 120, 140))
    # flag pole + German flag
    draw_line(p, bx + bw + 34, by - 44, bx + bw + 34, by + 66, 5, HULL)
    fx, fy = bx + bw + 34, by - 44
    draw_rect(p, fx, fy, 52, 12, (20, 20, 20))
    draw_rect(p, fx, fy + 12, 52, 12, (200, 32, 40))
    draw_rect(p, fx, fy + 24, 52, 12, (240, 196, 40))
    return p


def ill_nepal(w, h):
    p = panel(w, h, (206, 226, 238))
    # mountains
    fill_polys(p, [[(0, h - 90), (110, 60), (220, h - 90)]], (110, 124, 140))
    fill_polys(p, [[(120, h - 80), (250, 26), (384, h - 80)]],
               (88, 104, 124))
    fill_polys(p, [[(228, 62), (250, 26), (274, 64), (262, 58),
                     (250, 74), (238, 58)]], WHITE)
    fill_polys(p, [[(94, 92), (110, 60), (128, 94), (118, 88),
                     (110, 100), (102, 88)]], WHITE)
    # flooded plain + water
    draw_rect(p, 0, h - 96, w, 96, (70, 130, 150))
    import math
    for k in range(3):
        wy = h - 78 + k * 26
        pts = [(10 + j * 42, wy + 5 * math.sin(j * 1.7 + k))
               for j in range(9)]
        draw_polyline(p, pts, 4, (150, 196, 210))
    # half-submerged houses
    for (hx, hy) in ((56, h - 118), (268, h - 108)):
        draw_rect(p, hx, hy, 52, 34, (168, 120, 84))
        fill_polys(p, [[(hx - 6, hy), (hx + 26, hy - 20), (hx + 58, hy)]],
                   (120, 62, 48))
    return p


def ill_elnino(w, h):
    import math
    p = panel(w, h, (214, 230, 240))
    fill_disc(p, 86, 76, 52, (246, 183, 66))
    for i in range(8):
        a = math.pi * i / 4
        draw_line(p, 86 + 62 * math.cos(a), 76 + 62 * math.sin(a),
                  86 + 78 * math.cos(a), 76 + 78 * math.sin(a), 7,
                  (240, 160, 52))
    # thermometer
    draw_rect(p, 196, 40, 26, 150, WHITE)
    draw_rect(p, 201, 84, 16, 106, (208, 48, 48))
    fill_disc(p, 209, 208, 30, (208, 48, 48))
    draw_rect(p, 196, 40, 26, 150, (90, 90, 90))
    # sea waves
    draw_rect(p, 0, h - 74, w, 74, SEA)
    for k in range(2):
        wy = h - 56 + k * 28
        pts = [(8 + j * 44, wy + 6 * math.sin(j * 1.5 + k * 2.0))
               for j in range(9)]
        draw_polyline(p, pts, 5, (150, 196, 220))
    return p


def ill_bitcoin(w, h):
    p = panel(w, h, (238, 240, 244))
    # plunging chart
    pts = [(18, 52), (96, 66), (168, 60), (232, 118), (292, 176),
           (348, 238)]
    draw_polyline(p, pts, 9, (208, 48, 48))
    import math
    ax, ay = pts[-1]
    fill_polys(p, [[(ax, ay), (ax - 30, ay - 6), (ax - 8, ay - 28)]],
               (208, 48, 48))
    for (gx, gy) in ((18, 236), (126, 236), (234, 236), (342, 236)):
        draw_line(p, gx, 30, gx, 252, 2, (200, 202, 206))
    # coin
    fill_disc(p, 84, 92, 56, (240, 178, 60))
    fill_disc(p, 84, 92, 46, (248, 196, 84))
    dtxt_local = draw_text(p, 84, 92 + 34, "B", "serif_bold", 84,
                           (160, 104, 20), align="c")
    return p


def ill_chip(w, h):
    p = panel(w, h, (226, 234, 238))
    # capitol dome silhouette behind
    fill_polys(p, [[(238, 150), (258, 96), (282, 62), (300, 96),
                    (320, 150)]], (150, 160, 172))
    draw_rect(p, 232, 150, 94, 10, (150, 160, 172))
    draw_line(p, 279, 62, 279, 38, 4, (150, 160, 172))
    # chip
    draw_rect(p, 56, 66, 150, 150, (40, 44, 52))
    draw_rect(p, 84, 94, 94, 94, (64, 72, 84))
    draw_rect(p, 108, 118, 46, 46, (110, 122, 138))
    for i in range(4):
        pp = 74 + i * 36
        draw_rect(p, 30, pp, 26, 10, (150, 156, 164))
        draw_rect(p, 206, pp, 26, 10, (150, 156, 164))
        draw_rect(p, pp, 40, 10, 26, (150, 156, 164))
        draw_rect(p, pp, 216, 10, 26, (150, 156, 164))
    return p


def ill_ballot(w, h):
    p = panel(w, h, (232, 236, 240))
    # ballot paper going into the slot
    fill_polys(p, [[(150, 26), (238, 26), (238, 128), (150, 128)]],
               WHITE)
    draw_polyline(p, [(168, 88), (188, 106), (224, 58)], 10,
                  (40, 140, 70))
    draw_rect(p, 164, 44, 60, 8, (170, 174, 180))
    # box
    draw_rect(p, 84, 128, 216, 26, (90, 96, 108))
    draw_rect(p, 96, 140, 192, 12, (20, 22, 26))
    draw_rect(p, 72, 154, 240, 118, (110, 118, 132))
    draw_rect(p, 72, 154, 240, 14, (84, 90, 102))
    return p


ILL = {2: ill_kyiv, 3: ill_embassy, 4: ill_nepal, 5: ill_elnino,
       6: ill_bitcoin, 7: ill_chip, 8: ill_ballot}


# ----------------------------------------------------------------- map
# The dotted world map is a table of land spans on a 3-degree grid:
# row r is centred on latitude 67.5 - 3r, column c on longitude
# -166.5 + 3c, and each span gives the (first, last) land columns.
MAP_SPANS = {
    0: [(1, 7), (14, 20), (23, 30), (40, 46), (60, 70), (74, 90),
        (95, 112), (115, 119)],
    1: [(1, 9), (13, 22), (25, 33), (39, 47), (55, 60), (62, 80),
        (84, 100), (104, 119)],
    2: [(2, 10), (12, 34), (40, 46), (51, 52), (55, 59), (60, 90),
        (93, 118)],
    3: [(3, 8), (11, 36), (42, 45), (53, 54), (56, 75), (78, 95),
        (98, 110), (112, 116)],
    4: [(12, 36), (54, 70), (70, 105), (110, 114)],
    5: [(13, 35), (53, 54), (55, 68), (68, 102)],
    6: [(14, 34), (54, 66), (66, 100), (103, 104)],
    7: [(14, 33), (54, 64), (64, 98), (101, 103)],
    8: [(14, 33), (55, 62), (63, 68), (70, 97), (100, 102)],
    9: [(15, 33), (54, 60), (62, 67), (68, 96), (97, 98), (100, 101)],
    10: [(15, 32), (54, 58), (63, 70), (72, 95), (99, 100)],
    11: [(15, 31), (55, 66), (67, 72), (76, 80), (80, 94)],
    12: [(16, 30), (17, 24), (54, 68), (66, 71), (76, 80), (82, 93),
         (95, 95)],
    13: [(17, 24), (28, 29), (54, 69), (65, 70), (75, 79), (83, 88)],
    14: [(17, 23), (54, 70), (75, 78), (83, 89), (93, 94)],
    15: [(18, 22), (53, 71), (76, 77), (84, 88), (93, 94)],
    16: [(19, 22), (52, 72), (84, 87)],
    17: [(27, 33), (52, 72), (86, 87)],
    18: [(26, 35), (53, 71), (83, 86)],
    19: [(26, 36), (54, 70), (82, 85), (87, 90)],
    20: [(27, 37), (55, 69), (84, 86), (89, 93)],
    21: [(27, 38), (56, 68), (92, 96), (97, 100)],
    22: [(28, 38), (57, 67), (97, 102)],
    23: [(28, 39), (57, 67)],
    24: [(29, 39), (58, 66), (92, 95), (97, 101)],
    25: [(29, 40), (58, 66), (91, 102)],
    26: [(30, 40), (59, 65), (68, 69), (90, 103)],
    27: [(30, 40), (59, 65), (68, 69), (90, 104)],
    28: [(30, 39), (59, 64), (91, 103)],
    29: [(30, 38), (60, 64), (92, 102)],
    30: [(30, 37), (60, 63), (93, 100)],
    31: [(30, 36), (60, 63), (94, 99), (112, 113)],
    32: [(30, 35), (111, 113)],
    33: [(30, 34), (110, 111)],
    34: [(30, 33)],
    35: [(30, 32)],
    36: [(30, 32)],
    37: [(30, 31)],
    38: [(30, 31)],
    39: [(30, 30)],
    40: [(30, 30)],
}

# Numbered pins for the top stories: (lon, lat, dx, dy) in final px;
# (dx, dy) offsets the numbered disc from the true location dot.
PINS = {
    1: (56.3, 26.5, 16, -8),
    2: (30.5, 50.4, -17, -14),
    3: (35.0, 48.0, 17, 12),
    4: (84.1, 28.4, 14, -12),
    5: (-155.0, 2.0, -14, 11),
    6: (-74.0, 40.7, -15, -13),
    7: (-77.0, 38.9, 16, 13),
    8: (34.9, 31.9, 13, 11),
}

# Small unnumbered dots for the other stories' places.
EXTRA_DOTS = [
    (-0.1, 51.5), (12.6, 55.7), (10.7, 59.9), (77.2, 28.6),
    (139.7, 35.7), (117.2, 39.1), (44.5, 40.2), (21.0, 52.2),
    (4.4, 50.8), (-66.9, 10.5), (46.7, 24.6), (44.4, 33.3),
    (48.0, 29.4), (106.8, -6.2), (114.2, 22.3), (-79.4, 43.7),
    (-119.0, 37.0), (-68.2, -16.5), (12.5, 41.9), (129.9, 32.8),
    (103.8, 1.35), (-43.2, -22.9), (28.2, -25.7), (55.3, 25.2),
]

MAP_LON0, MAP_LON1 = -170.0, 190.0
MAP_LAT0, MAP_LAT1 = 68.0, -57.0     # top, bottom


def draw_map(cv, x0, y0, w, h):
    """Dotted world map inside the final-px box (x0, y0, w, h)."""
    def px(lon):
        return x0 + (lon - MAP_LON0) * w / (MAP_LON1 - MAP_LON0)

    def py(lat):
        return y0 + (MAP_LAT0 - lat) * h / (MAP_LAT0 - MAP_LAT1)

    dot = (96, 100, 104)
    for r, spans in MAP_SPANS.items():
        lat_c = 67.5 - 3 * r
        yy = py(lat_c) * S
        for (c0, c1) in spans:
            for c in range(c0, c1 + 1):
                lon_c = -166.5 + 3 * c
                fill_disc(cv, px(lon_c) * S, yy, 1.5 * S, dot)
    for (lon, lat) in EXTRA_DOTS:
        fill_disc(cv, px(lon) * S, py(lat) * S, 2.2 * S, (70, 70, 72))
    for num in sorted(PINS):
        lon, lat, dx, dy = PINS[num]
        tx_, ty_ = px(lon), py(lat)
        cxp, cyp = tx_ + dx, ty_ + dy
        draw_line(cv, tx_ * S, ty_ * S, cxp * S, cyp * S, 1 * S,
                  (150, 60, 60))
        fill_disc(cv, tx_ * S, ty_ * S, 2.6 * S, INK)
        fill_disc(cv, cxp * S, cyp * S, 10 * S, RED)
        dtxt(cv, cxp, cyp + 4.5, str(num), "sans_bold", 13,
             (255, 255, 255), align="c")


# ------------------------------------------------------------ page build
def drect(cv, x, y, w, h, color):
    draw_rect(cv, x * S, y * S, w * S, h * S, color)


def dborder(cv, x, y, w, h, color=INK, t=1):
    drect(cv, x, y, w, t, color)
    drect(cv, x, y + h - t, w, t, color)
    drect(cv, x, y, t, h, color)
    drect(cv, x + w - t, y, t, h, color)


def build_page():
    cv = Canvas(W, H, PAPER)
    cx = 512

    # ---------------- masthead
    drect(cv, M, 8, CW, 3, INK)
    drect(cv, M, 15, CW, 1, INK)
    dtxt(cv, cx, 38, "ONE DAY · ONE PAGE · THE WHOLE WORLD",
         "sans_bold", 13.5, RED, tracking=3, align="c")
    name = "THE DAILY LEDGER"
    size = 92.0
    while twidth("serif_bold", name, size) > CW:
        size -= 2
    dtxt(cv, cx, 112, name, "serif_bold", size, INK, align="c")
    REGIONS["masthead_size"] = size
    drect(cv, M, 122, CW, 5, INK)
    drect(cv, M, 131, CW, 1, INK)
    dtxt(cv, M, 156, "MORNING EDITION", "sans_bold", 13, INK,
         tracking=1)
    dtxt(cv, cx, 158, "Thursday 3 December 2026", "sans_bold", 21, INK,
         align="c")
    dtxt(cv, M + CW, 156, "ALL TIMES UTC", "sans_bold", 13, INK,
         tracking=1, align="r")
    drect(cv, M, 166, CW, 1, INK)

    # chips (left) + UTC band (right)
    x = M
    for t in CHIPS:
        wch = twidth("sans_bold", t, 13, 0) + 10
        fill_polys(cv, [rounded_rect_pts(x * S, 174 * S, wch * S,
                                         24 * S, 7 * S)], INK)
        fill_polys(cv, [rounded_rect_pts((x + 1) * S, 175 * S,
                                         (wch - 2) * S, 22 * S, 6 * S)],
                   PAPER)
        dtxt(cv, x + wch / 2, 191, t, "sans_bold", 13, INK,
             align="c")
        x += wch + 8
    REGIONS["chips_end"] = x
    band = "UTC 00-24 · TOKYO +09 · LONDON +00 · NEW YORK -05"
    dtxt(cv, M + CW, 191, band, "sans", 13, DARKGRAY, align="r")
    REGIONS["band_start"] = M + CW - twidth("sans", band, 13)
    drect(cv, M, 202, CW, 1, INK)

    # ---------------- lead story + map
    ly, lh = 210, 142
    drect(cv, M, ly, 492, lh, CARD)
    dborder(cv, M, ly, 492, lh)
    lead_art = ill_tanker(200 * S, lh * S)
    cv.blit(lead_art, M * S, ly * S)
    dborder(cv, M, ly, 200, lh)
    tx = M + 212
    tw = 492 - 212 - 8
    drect(cv, tx, ly + 8, 20, 20, RED)
    dtxt(cv, tx + 10, ly + 23, "1", "sans_bold", 13, (255, 255, 255),
         align="c")
    dtxt(cv, tx + 26, ly + 23, "MIDDLE EAST — HORMUZ",
         "sans_bold", 13, RED, tracking=0.5)
    lines = wrap2(LEAD_HEAD, "serif_bold", 23, tw, tw)
    check_fit("lead_head", lines, 2)
    yy = ly + 54
    for ln in lines:
        dtxt(cv, tx, yy, ln, "serif_bold", 23, INK)
        yy += 25
    lines = wrap2(LEAD_SUM, "sans", 13.5, tw, tw)
    check_fit("lead_sum", lines, 3)
    yy = ly + 100
    for ln in lines:
        dtxt(cv, tx, yy, ln, "sans", 13.5, INK)
        yy += 16.5

    # map panel
    mx = M + 504
    drect(cv, mx, ly, 472, lh, CARD)
    dborder(cv, mx, ly, 472, lh)
    dtxt(cv, mx + 12, ly + 19, "THE DAY ON THE MAP", "sans_bold", 13,
         RED, tracking=1)
    dtxt(cv, mx + 472 - 12, ly + 19, "PINS 1-8 = TOP STORIES", "sans",
         13, DARKGRAY, align="r")
    draw_map(cv, mx + 12, ly + 26, 448, 108)

    # ---------------- illustrated top stories (grid)
    cols = [M, M + 329, M + 658]
    rows = [358, 436, 514]
    pos = {}
    order = [(r, c) for r in range(3) for c in range(3)]
    for i, (num, region, head, summ) in enumerate(TOP):
        r, c = order[i]
        pos[num] = (cols[c], rows[r])
    for (num, region, head, summ) in TOP:
        x, y = pos[num]
        drect(cv, x, y, 317, 72, CARD)
        dborder(cv, x, y, 317, 72)
        art = ILL[num](96 * S, 72 * S)
        cv.blit(art, x * S, y * S)
        dborder(cv, x, y, 96, 72)
        tx = x + 104
        tw = 317 - 104 - 8
        drect(cv, tx, y + 5, 18, 18, RED)
        dtxt(cv, tx + 9, y + 18, str(num), "sans_bold", 13,
             (255, 255, 255), align="c")
        numw = 24
        lines = wrap2(head, "serif_bold", 15, tw - numw, tw)
        check_fit(f"top{num}_head", lines, 2)
        yy = y + 20
        for li, ln in enumerate(lines):
            off = numw if li == 0 else 0
            dtxt(cv, tx + off, yy, ln, "serif_bold", 15, INK)
            yy += 17.5
        lines = wrap2(summ, "sans", 13, tw, tw)
        check_fit(f"top{num}_sum", lines, 2)
        yy = y + 53
        for ln in lines:
            dtxt(cv, tx, yy, ln, "sans", 13, INK)
            yy += 14.5

    # ---------------- the day in numbers (grid row 3, cols 2-3)
    nx, ny = cols[1], rows[2]
    drect(cv, nx, ny, 647, 72, CARD)
    dborder(cv, nx, ny, 647, 72)
    dtxt(cv, nx + 12, ny + 30, "THE DAY", "sans_bold", 15, RED,
         tracking=1)
    dtxt(cv, nx + 12, ny + 52, "IN NUMBERS", "sans_bold", 15, RED,
         tracking=1)
    ex = nx + 128
    for i, (big, label) in enumerate(NUMBERS):
        cxx = ex + (i % 3) * 172
        cyy = ny + 5 + (i // 3) * 34
        if twidth("sans_bold", label, 13) > 168:
            PROBLEMS.append(f"numbers label too wide: {label}")
        dtxt(cv, cxx, cyy + 14, big, "serif_bold", 16, INK)
        dtxt(cv, cxx, cyy + 28, label, "sans_bold", 13, DARKGRAY)

    # ---------------- compact stories
    y0 = 592
    colw = 235
    colx = [M + i * (colw + 12) for i in range(4)]
    for i, (num, head, summ) in enumerate(COMPACT):
        r, c = divmod(i, 4)
        x = colx[c]
        y = y0 + r * 46
        drect(cv, x, y, colw, 1, HAIR)
        nstr = str(num)
        numw = twidth("serif_bold", nstr, 13.5) + 5
        lines = wrap2(head, "serif_bold", 13.5, colw - numw, colw)
        check_fit(f"c{num}_head", lines, 2)
        dtxt(cv, x, y + 16, nstr, "serif_bold", 13.5, RED)
        yy = y + 16
        for li, ln in enumerate(lines):
            off = numw if li == 0 else 0
            dtxt(cv, x + off, yy, ln, "serif_bold", 13.5, INK)
            yy += 15.5
        lines = wrap2(summ, "sans", 13, colw, colw)
        check_fit(f"c{num}_sum", lines, 1)
        dtxt(cv, x, y + 45, summ, "sans", 13, DARKGRAY)

    # ---------------- footer / date check
    drect(cv, M, 966, CW, 1, INK)
    dtxt(cv, M, 990, "DATE CHECK", "sans_bold", 13, RED, tracking=1)
    note = ("Every story on this page happened, or was first reported, "
            "on Thursday 3 December 2026 in at least one time zone. "
            "Figures are as reported by the tagged sources.")
    lines = wrap2(note, "sans", 13, 630, 630)
    check_fit("datecheck", lines, 2)
    yy = 990
    for ln in lines:
        dtxt(cv, M + 106, yy, ln, "sans", 13, INK)
        yy += 16
    dtxt(cv, M + CW, 990, "THE DAILY LEDGER", "sans_bold", 13, INK,
         align="r")
    dtxt(cv, M + CW, 1006, "SET IN DEJAVU · DRAWN BY PROGRAM", "sans",
         13, DARKGRAY, align="r")
    return cv


# ------------------------------------------------------------------ main
def main():
    cv = build_page()
    planes = downscale(cv)
    png = encode_png(planes)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.png")
    with open(path, "wb") as f:
        f.write(png)
    print("wrote", path, len(png), "bytes")
    print("REGIONS", REGIONS)
    if PROBLEMS:
        print("PROBLEMS:")
        for p in PROBLEMS:
            print(" -", p)
    return 0


if __name__ == "__main__":
    sys.exit(main())
