import pyreadr, os, json, hashlib
names=['atp_matches_2019','wta_matches_2019','english_football','italian_football','pga_results','mlb_teams_2019','mlb_teams_2024','warriors_2016','warriors_2019']
out='dist/data'
meta={}
for n in names:
    df=pyreadr.read_r(f'raw/sportsR/data/{n}.rda')[n]
    p=f'{out}/{n}.csv'; df.to_csv(p,index=False)
    meta[n]={'rows':int(df.shape[0]),'cols':int(df.shape[1]),'columns':list(df.columns),
             'csv_bytes':os.path.getsize(p),'csv_md5':hashlib.md5(open(p,'rb').read()).hexdigest(),
             'rda_md5':hashlib.md5(open(f'raw/sportsR/data/{n}.rda','rb').read()).hexdigest()}
    print(n, meta[n]['rows'], meta[n]['cols'], meta[n]['csv_bytes'])
json.dump(meta,open('build/extract_meta.json','w'),indent=1)
