import streamlit as st
from datetime import datetime, timezone

st.set_page_config(page_title='HydrogenOrg Research Suite V3', page_icon='⚡', layout='wide', initial_sidebar_state='expanded')

PLASMA_URL='https://hydrogenorgplasmavsconventionalhydrogensimulatorv2-53vqgkmhhe9.streamlit.app/'
SITE_URL='https://hydrogenorg.ch/en/'
CONTACT_URL='https://hydrogenorg.ch/en/contact/'
JOIN_URL='https://hydrogenorg.ch/en/join/'
PARTNERS_URL='https://hydrogenorg.ch/en/for-partners-funders/'
SIM_URL='https://hydrogenorg.ch/en/open-simulation-infrastructure/'
DESAL_URL='https://hydrogenorg.ch/en/plasma-desalination-systems/'

MODULES={
'Plasma Hydrogen':('PH','ONLINE','Compare plasma-assisted assumptions with alkaline and PEM electrolysis.',PLASMA_URL),
'Geothermal':('GT','RESEARCH','Model geothermal baselines, thermal offsets and heat recovery.',SIM_URL),
'Desalination':('H2O','RESEARCH','Explore water output, brine concentration, salt recovery and energy integration.',DESAL_URL),
'Marine Systems':('MS','DEVELOPMENT','Evaluate hybrid-electric vessels, fuel cells, batteries and heat recovery.',SIM_URL),
'Reactor Engineering':('RE','DEVELOPMENT','Structure plasma-reactor temperature, pressure, pulse and safety assumptions.',SIM_URL),
'Economic Analysis':('EA','PLANNED','Compare energy cost, CAPEX/OPEX and pilot economics.',PARTNERS_URL),
}

st.markdown('''
<style>
:root{--bg:#04101b;--panel:#0b1d2d;--panel2:#10283c;--line:rgba(255,255,255,.09);--text:#f2f8fb;--muted:#92a7b7;--cyan:#17c7ff;--green:#66d04b;--orange:#ff914d}
.stApp{background:radial-gradient(circle at 82% 4%,rgba(23,199,255,.11),transparent 26%),radial-gradient(circle at 10% 34%,rgba(102,208,75,.07),transparent 24%),linear-gradient(180deg,var(--bg),#030b13);color:var(--text)}
.block-container{max-width:1540px;padding-top:1rem;padding-bottom:4rem}
[data-testid="stSidebar"]{background:#06131f;border-right:1px solid var(--line)}
[data-testid="stSidebar"] *{color:var(--text)}
h1,h2,h3,h4{color:var(--text)!important}p,li{color:var(--muted)}
.shell{border:1px solid var(--line);border-radius:18px;background:rgba(7,23,37,.84);box-shadow:0 28px 90px rgba(0,0,0,.24)}
.top{display:flex;justify-content:space-between;align-items:center;gap:18px;padding:15px 18px;margin-bottom:16px}.brand{font-size:19px;font-weight:950;letter-spacing:1.5px;text-transform:uppercase}.brand span{color:var(--green)}.online{color:var(--green);font-size:11px;font-weight:900;letter-spacing:1px;text-transform:uppercase}.dot{display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--green);box-shadow:0 0 15px var(--green);margin-right:8px}
.hero{padding:34px;margin-bottom:18px;position:relative;overflow:hidden}.hero:after{content:'H2';position:absolute;right:35px;top:-10px;font-size:190px;font-weight:950;color:rgba(23,199,255,.035)}.kicker{color:var(--green);font-size:11px;font-weight:950;letter-spacing:1.8px;text-transform:uppercase}.title{font-size:50px;line-height:1.02;font-weight:950;letter-spacing:1.4px;text-transform:uppercase;max-width:1050px;margin-top:10px}.title span{color:var(--cyan)}.lead{font-size:18px;line-height:1.65;max-width:1050px;color:var(--muted);margin-top:16px}.pills{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}.pill{padding:8px 11px;border:1px solid var(--line);border-radius:999px;color:#bad0de;font-size:10px;font-weight:900;letter-spacing:.8px;text-transform:uppercase;background:rgba(255,255,255,.025)}
.metrics{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:18px 0}.metric{padding:19px;border:1px solid var(--line);border-radius:15px;background:linear-gradient(180deg,rgba(16,40,60,.86),rgba(7,23,37,.9))}.metric small{display:block;color:var(--muted);font-size:10px;font-weight:900;letter-spacing:1px;text-transform:uppercase}.metric strong{display:block;color:var(--text);font-size:25px;margin-top:10px}.metric em{display:block;color:var(--cyan);font-size:11px;font-style:normal;margin-top:7px}
.section{padding:24px;margin-top:18px}.section h2{font-size:27px;letter-spacing:1px;text-transform:uppercase;margin:0 0 6px}.section .intro{font-size:13px;margin:0 0 18px}.modules{display:grid;grid-template-columns:repeat(3,1fr);gap:15px}.card{min-height:245px;padding:21px;border:1px solid var(--line);border-radius:15px;background:linear-gradient(180deg,rgba(16,40,60,.88),rgba(7,23,37,.97));position:relative;overflow:hidden}.card:before{content:'';position:absolute;left:0;top:0;width:100%;height:3px;background:linear-gradient(90deg,var(--cyan),var(--green),var(--orange))}.icon{width:52px;height:52px;border:1px solid rgba(23,199,255,.35);border-radius:50%;display:flex;align-items:center;justify-content:center;color:var(--cyan);font-weight:950;background:rgba(23,199,255,.05);margin-bottom:17px}.card h3{font-size:17px;text-transform:uppercase;margin:0 0 10px}.card p{font-size:13px;line-height:1.58;margin:0}.status{position:absolute;right:16px;top:16px;padding:6px 9px;border:1px solid var(--line);border-radius:999px;font-size:9px;font-weight:950;letter-spacing:.8px}.status.ONLINE{color:var(--green)}.status.RESEARCH{color:var(--cyan)}.status.DEVELOPMENT{color:var(--orange)}.status.PLANNED{color:#c59cff}
.map{padding:20px;border:1px solid var(--line);border-radius:16px;background:radial-gradient(circle at 50% 50%,rgba(23,199,255,.06),transparent 42%),rgba(4,16,27,.64)}.map svg{width:100%;height:auto;display:block}.map .node{fill:#0c263a;stroke:#1bbbe9;stroke-width:1.5}.map .center{fill:#123a2a;stroke:#66d04b;stroke-width:2}.map .link{stroke:#24465d;stroke-width:2}.map .pulse{stroke:#17c7ff;stroke-width:3;stroke-dasharray:7 8}.map text{font-family:Arial,sans-serif}.map .label{fill:#f1f7fb;font-size:14px;font-weight:800;text-anchor:middle}.map .sub{fill:#8fa7b9;font-size:10px;text-anchor:middle}
.path{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}.step{padding:18px;border:1px solid var(--line);border-radius:14px;background:rgba(255,255,255,.022)}.step b{color:var(--green);font-size:11px;letter-spacing:1px}.step h4{font-size:15px;text-transform:uppercase;margin:9px 0}.step p{font-size:12px;line-height:1.5;margin:0}
.head{padding:28px;margin-bottom:16px}.head h1{font-size:38px;text-transform:uppercase;margin:.3rem 0}.note{padding:15px;border-left:4px solid var(--orange);background:rgba(255,145,77,.08);border-radius:8px;color:#d9c0b1;font-size:13px;line-height:1.55}.access{display:grid;grid-template-columns:1fr 1fr;gap:14px}.access-card{padding:20px;border:1px solid var(--line);border-radius:15px;background:rgba(255,255,255,.025)}.footer{padding:20px;margin-top:18px;font-size:12px;color:var(--muted)}
div.stButton>button,div.stLinkButton>a{border-radius:8px!important;min-height:45px!important;font-weight:850!important}
@media(max-width:1050px){.modules{grid-template-columns:1fr 1fr}.metrics,.path{grid-template-columns:1fr 1fr}}@media(max-width:680px){.modules,.metrics,.path,.access{grid-template-columns:1fr}.title{font-size:35px}.hero{padding:24px}.top{flex-direction:column;align-items:flex-start}}
</style>
''',unsafe_allow_html=True)

if 'opens' not in st.session_state: st.session_state.opens=0
if 'last' not in st.session_state: st.session_state.last='Dashboard'

st.sidebar.markdown('## HYDROGENORG')
st.sidebar.caption('Research Suite V3 · Command Environment')
page=st.sidebar.radio('Workspace',['Dashboard']+list(MODULES.keys())+['Reports & Validation','Access Control'])
if page in MODULES and st.session_state.last!=page: st.session_state.opens+=1
st.session_state.last=page

password=''
try: password=str(st.secrets.get('RESEARCH_ACCESS_PASSWORD',''))
except Exception: pass
entered=st.sidebar.text_input('Research access',type='password') if password else ''
unlocked=bool(password and entered==password)
st.sidebar.success('Research layer unlocked') if unlocked else st.sidebar.info('Public research mode')
st.sidebar.markdown('---')
st.sidebar.link_button('HydrogenOrg.ch',SITE_URL,width='stretch')
st.sidebar.link_button('Contact',CONTACT_URL,width='stretch')
st.sidebar.link_button('Join',JOIN_URL,width='stretch')

st.markdown("<div class='shell top'><div class='brand'>HYDROGEN<span>ORG.CH</span> · RESEARCH SUITE V3</div><div class='online'><span class='dot'></span>Platform online</div></div>",unsafe_allow_html=True)

if page=='Dashboard':
    st.markdown("""<section class='shell hero'><div class='kicker'>HydrogenOrg Integrated Research Environment</div><div class='title'>Test assumptions. Connect systems. Prepare <span>technical validation.</span></div><div class='lead'>A modular command environment for plasma hydrogen, geothermal energy, desalination, marine systems, reactor engineering and pilot economics. Public research builds curiosity; protected layers organize deeper technical collaboration.</div><div class='pills'><span class='pill'>Open research</span><span class='pill'>Interactive simulation</span><span class='pill'>Expert review</span><span class='pill'>Pilot pathway</span></div></section>""",unsafe_allow_html=True)
    st.markdown(f"""<div class='metrics'><div class='metric'><small>Research modules</small><strong>{len(MODULES)}</strong><em>Modular architecture</em></div><div class='metric'><small>Live simulator</small><strong>Plasma H2</strong><em>Public comparison online</em></div><div class='metric'><small>Workspace activity</small><strong>{st.session_state.opens}</strong><em>Modules opened this session</em></div><div class='metric'><small>Validation level</small><strong>Conceptual</strong><em>Expert evidence required</em></div></div>""",unsafe_allow_html=True)
    a,b,c=st.columns(3)
    with a: st.link_button('Launch Plasma Comparison',PLASMA_URL,width='stretch')
    with b: st.link_button('Review the Model',CONTACT_URL,width='stretch')
    with c: st.link_button('Partners & Funders',PARTNERS_URL,width='stretch')
    st.markdown("""<section class='shell section'><h2>Research ecosystem</h2><p class='intro'>One connected platform rather than isolated projects.</p><div class='map'><svg viewBox='0 0 1100 570'><line class='link' x1='550' y1='285' x2='230' y2='130'/><line class='link' x1='550' y1='285' x2='870' y2='130'/><line class='link' x1='550' y1='285' x2='180' y2='390'/><line class='link' x1='550' y1='285' x2='920' y2='390'/><line class='link' x1='550' y1='285' x2='550' y2='505'/><line class='pulse' x1='550' y1='285' x2='550' y2='70'/><circle class='center' cx='550' cy='285' r='92'/><text class='label' x='550' y='278'>HYDROGENORG</text><text class='sub' x='550' y='300'>Research · Simulation · Validation</text><circle class='node' cx='230' cy='130' r='74'/><text class='label' x='230' y='126'>PLASMA H2</text><text class='sub' x='230' y='148'>Energy comparison</text><circle class='node' cx='870' cy='130' r='74'/><text class='label' x='870' y='126'>GEOTHERMAL</text><text class='sub' x='870' y='148'>Thermal baseline</text><circle class='node' cx='180' cy='390' r='74'/><text class='label' x='180' y='386'>DESALINATION</text><text class='sub' x='180' y='408'>Water + salt recovery</text><circle class='node' cx='920' cy='390' r='74'/><text class='label' x='920' y='386'>MARINE</text><text class='sub' x='920' y='408'>Hybrid systems</text><circle class='node' cx='550' cy='505' r='58'/><text class='label' x='550' y='501'>ECONOMICS</text><text class='sub' x='550' y='521'>Pilot pathway</text><circle class='node' cx='550' cy='70' r='58'/><text class='label' x='550' y='66'>REACTOR</text><text class='sub' x='550' y='86'>Engineering</text></svg></div></section>""",unsafe_allow_html=True)
    cards=''.join([f"<div class='card'><span class='status {s}'>{s}</span><div class='icon'>{code}</div><h3>{name}</h3><p>{desc}</p></div>" for name,(code,s,desc,url) in MODULES.items()])
    st.markdown(f"<section class='shell section'><h2>Research modules</h2><p class='intro'>Open a module from the workspace menu for its dedicated command view.</p><div class='modules'>{cards}</div></section>",unsafe_allow_html=True)
    st.markdown("""<section class='shell section'><h2>Validation pathway</h2><p class='intro'>The platform separates curiosity from evidence.</p><div class='path'><div class='step'><b>01 · QUESTION</b><h4>Create curiosity</h4><p>Start with a relevant technical question rather than a finished claim.</p></div><div class='step'><b>02 · SIMULATION</b><h4>Expose assumptions</h4><p>Allow visitors to change inputs and observe the consequences.</p></div><div class='step'><b>03 · REVIEW</b><h4>Invite expertise</h4><p>Ask specialists to challenge losses, formulas and boundaries.</p></div><div class='step'><b>04 · VALIDATION</b><h4>Prepare pilots</h4><p>Define measurements, partners, funding and a deployment vehicle.</p></div></div></section>""",unsafe_allow_html=True)
    st.markdown(f"<div class='shell footer'><strong>HydrogenOrg operating principle:</strong> HydrogenOrg is the open research and simulation layer. Future companies and pilot vehicles are the deployment layer.<br><br>V3 build: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}</div>",unsafe_allow_html=True)

elif page in MODULES:
    module_code, module_status, module_description, module_url = MODULES[page]

    st.markdown(
        f"""
        <section class='shell head'>
          <div class='kicker'>Module {module_code} · {module_status}</div>
          <h1>{page}</h1>
          <p>{module_description}</p>
        </section>
        """,
        unsafe_allow_html=True,
    )

    purpose_col, actions_col = st.columns([1.15, 0.85], gap='large')

    with purpose_col:
        st.markdown(
            f"""
            <section class='shell section'>
              <h2>Current purpose</h2>
              <p class='intro'>{module_description}</p>
              <div class='note'>
                This module belongs to an early-stage research environment.
                Its outputs must not be presented as certified industrial performance.
              </div>
            </section>
            """,
            unsafe_allow_html=True,
        )

    with actions_col:
        st.markdown(
            """
            <section class='shell section'>
              <h2>Module actions</h2>
              <p class='intro'>Open the related public resource or start a qualified discussion.</p>
            </section>
            """,
            unsafe_allow_html=True,
        )
        st.link_button('Open linked resource', module_url, width='stretch')
        st.link_button('Technical review request', CONTACT_URL, width='stretch')
        st.link_button('Discuss partnership', PARTNERS_URL, width='stretch')

    if page == 'Plasma Hydrogen':
        st.link_button('Launch live simulator', PLASMA_URL, width='stretch')
    elif unlocked:
        st.success('Protected research layer unlocked. Advanced module development can be inserted here.')
    else:
        st.warning('The advanced workspace for this module is reserved for the protected research layer.')

elif page=='Reports & Validation':
    st.markdown("<section class='shell head'><div class='kicker'>Evidence Management</div><h1>Reports & Validation</h1><p>Organize assumptions, model versions, expert comments, measurement requirements and pilot-readiness criteria.</p></section>",unsafe_allow_html=True)
    for item in ['System boundaries documented','Energy inputs and auxiliary loads included','Reference technology defined','Uncertainty ranges identified','Experimental measurement plan prepared','Independent technical review requested']:
        st.checkbox(item,key=item)
    st.link_button('Submit a technical review request',CONTACT_URL,width='stretch')

else:
    st.markdown("<section class='shell head'><div class='kicker'>Platform Access Architecture</div><h1>Public and Protected Research</h1><p>Keep the curiosity-generating layer public while reserving advanced models, documentation and partner materials for approved access.</p></section>",unsafe_allow_html=True)
    st.markdown("""<div class='access'><div class='access-card'><h3>Public research</h3><ul><li>Dashboard and ecosystem map</li><li>Plasma comparison simulator</li><li>Visible assumptions and limitations</li><li>Contact and technical-review routes</li></ul></div><div class='access-card'><h3>Protected research</h3><ul><li>Advanced sensitivity models</li><li>Engineering documentation</li><li>Scenario and report exports</li><li>Partner and pilot materials</li></ul></div></div>""",unsafe_allow_html=True)
    st.info('Add RESEARCH_ACCESS_PASSWORD in Streamlit App settings → Secrets to activate protected access.')
