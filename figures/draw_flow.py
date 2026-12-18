import matplotlib.pyplot as plt
from matplotlib.patches import Circle,FancyBboxPatch
from pathlib import Path
fig=plt.figure(figsize=(8.4,7.85))
ax=fig.add_axes([0,0,1,1],xlim=(0,840),ylim=(785,0))
ax.axis('off')
steps=[
('Set the FSP1 reference','Match the MANE protein sequence to UniProt Q9BRQ8.'),
('Filter human DNA variants','Keep high-quality single-base changes in AIFM2 from gnomAD.'),
('Identify missense variants','Use VEP annotations and verify each amino acid change.'),
('Map observed substitutions','Count each distinct amino acid change once per position.'),
('List possible substitutions','Use allele number (AN) to select well-covered codons.','List the amino acid changes reachable by one base change.'),
('Test for fewer substitutions at functional sites','Compare the observed count with the count expected by chance.')]
for i,(title,*detail) in enumerate(steps):
 y=[57,182,307,432,567,708][i]
 h=122 if i==4 else 98
 col='#136454' if i<5 else '#103e38'
 ink='white' if i==5 else '#143d37'
 ax.add_patch(FancyBboxPatch((10,y-h/2),820,h,boxstyle='round,pad=0,rounding_size=13',fc=col if i==5 else '#edf5f2',ec='none'))
 if i:ax.annotate('',(55,y-h/2-1),(55,prev+1),arrowprops=dict(arrowstyle='-|>',mutation_scale=14,lw=1.7,color=col))
 prev=y+h/2
 ax.add_patch(Circle((55,y),24,fc='white' if i==5 else col))
 ax.text(55,y,str(i+1),ha='center',va='center',fontsize=16,weight='bold',color=col if i==5 else 'white')
 ax.text(100,y-15*len(detail),title,fontsize=17,weight='bold',va='center',color=ink)
 for j,line in enumerate(detail):ax.text(100,y-15*len(detail)+34+j*27,line,fontsize=13,va='center',color='#e2f5ef' if i==5 else '#304d4b')
for ext in ['png','svg','pdf']:fig.savefig(Path(__file__).with_name('Figure0_FSP1_workflow.'+ext),dpi=210)
