from pathlib import Path
__file__=str(Path('upstairs.py').resolve())
code=Path(__file__).read_text().replace('scene.cycles.use_denoising=False','scene.cycles.use_denoising=True\nscene.cycles.denoiser="OPENIMAGEDENOISE"\nscene.cycles.denoising_use_gpu=False').replace('(.095,.132,.245)','(.043,.087,.201)').replace('342,1.8,1.921','377,1.3,1.321').replace('163,1.2,1.76','102,.96,1.76').replace('108,1.41,2.04','54,1.41,2.04').replace('74,.39,2.385','47,.39,2.385').replace('=1.55','=0.78').replace('=3.7\nnt','=2.4\nnt')
exec(compile(code,__file__,'exec'))