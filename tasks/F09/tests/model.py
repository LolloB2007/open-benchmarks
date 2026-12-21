REV=[530,561.8,589.9,613.5,631.9]; EB=[98.1,106.7,112.1,116.6,120.1]; DEP=[21,22,23,24,25]; CAP=[30,31,30,29,28]; NWC=[60,63.6,67.4,70.8,73.6,75.8]
def dcf(w=.085, g=.02, m=0, c=1):
    f=[(e-m*r-d)*.76+d-k*c-(NWC[i+1]-NWC[i]) for i,(r,e,d,k) in enumerate(zip(REV,EB,DEP,CAP))]
    ev=sum(x/(1+w)**(i+1) for i,x in enumerate(f))+f[-1]*(1+g)/(w-g)/(1+w)**5
    eq=ev-165-12
    return f,ev,eq,eq/24.5
CASES=dict(wacc_up=dict(w=.095),growth_down=dict(g=.015),margin_down=dict(m=.02),capex_up=dict(c=1.1))
