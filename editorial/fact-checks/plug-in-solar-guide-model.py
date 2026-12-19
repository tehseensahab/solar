# Model behind the output table in /posts/plug-in-solar-guide/ (run 2026-12-19, pvlib 0.16.1). Same method as roof-direction-shading-solar-model.py; adds vertical (railing) cases.
# PVWatts-style: Perez transposition, physical IAM, SAPM cell temp, -0.37%/C, 14% losses, DC/AC 1.2, 96% inverter.
import os, pvlib, pandas as pd, numpy as np
d=os.path.join(os.path.dirname(pvlib.__file__),'data')
def load(name):
    if name.endswith('CSV'):
        df,m=pvlib.iotools.read_tmy3(os.path.join(d,name),map_variables=True)
        lat,lon,alt=m['latitude'],m['longitude'],m['altitude']; city=m['Name']
        ghi,dni,dhi,ta,ws=df.ghi,df.dni,df.dhi,df.temp_air,df.wind_speed
    else:
        df,m=pvlib.iotools.read_tmy2(os.path.join(d,name))
        lat,lon,alt=m['latitude'],m['longitude'],m['altitude']; city=m['City']
        ghi,dni,dhi,ta,ws=df.GHI,df.DNI,df.DHI,df.DryBulb/10,df.Wspd/10
    times=df.index - pd.Timedelta('30min')
    return city,lat,lon,alt,times,ghi.values,dni.values,dhi.values,ta.values,ws.values
def run(name,tilt,az):
    city,lat,lon,alt,times,ghi,dni,dhi,ta,ws=load(name)
    loc=pvlib.location.Location(lat,lon,altitude=alt)
    sp=loc.get_solarposition(times)
    dni_extra=pvlib.irradiance.get_extra_radiation(times)
    poa=pvlib.irradiance.get_total_irradiance(tilt,az,sp.apparent_zenith,sp.azimuth,pd.Series(dni,times),pd.Series(ghi,times),pd.Series(dhi,times),dni_extra=dni_extra,model='perez',albedo=0.2)
    aoi=pvlib.irradiance.aoi(tilt,az,sp.apparent_zenith,sp.azimuth)
    iam=pvlib.iam.physical(aoi)
    eff=(poa.poa_direct*iam+poa.poa_diffuse).fillna(0).clip(lower=0)
    tc=pvlib.temperature.sapm_cell(poa.poa_global.fillna(0),pd.Series(ta,times),pd.Series(ws,times),**pvlib.temperature.TEMPERATURE_MODEL_PARAMETERS['sapm']['open_rack_glass_polymer'])
    pdc=pvlib.pvsystem.pvwatts_dc(eff,tc,1000,-0.0037)
    pdc=pdc*(1-0.14)
    pac=pvlib.inverter.pvwatts(pdc,1000/1.2,eta_inv_nom=0.96)
    return city,lat,pac.clip(lower=0).sum()/1000, poa.poa_global.fillna(0).sum()/1000
for f in ['723170TYA.CSV']:  # Greensboro, NC TMY3 bundled with pvlib 0.16.1
    base=None
    for lab,t,a in [('South',26.6,180),('Flat',0,180),('South vertical',90,180),('South 70',70,180),('Southwest vertical',90,225),('East vertical',90,90),('West vertical',90,270),('North vertical',90,0)]:
        c,lat,kwh,poa=run(f,t,a)
        base=base or kwh
        e=kwh*0.36
        print(f"{lab} | {kwh:.0f} kWh/kW | {kwh/base*100:.0f}% | 360 W kit {e:.0f} kWh/yr | ${e*.1817:.0f}/yr at 18.17c | payback 599: {599/(e*.1817):.1f} y, 432+29: {461/(e*.1817):.1f} y")
