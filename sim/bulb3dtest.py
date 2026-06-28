import params
import runsim
import odors
from math import sqrt

import nvtx

params.sniff_invl_min = params.sniff_invl_max = 500
params.training_exc = params.training_inh = True

from neuron import h
h('sigslope_AmpaNmda=5')
h('sigslope_FastInhib=5')
h('sigexp_AmpaNmda=4')
params.odor_sequence = [ ('Onion', 50, 1000, 1e+9) ]
#runsim.build_part_model([5,37,32,78,7], [])
#scale_factor = 2
#runsim.build_part_model([scale_factor * 5, scale_factor * 37, scale_factor * 32, scale_factor * 78, scale_factor * 7], [])
#runsim.build_part_model([5,37,32,78,7], [])
runsim.build_complete_model()

with nvtx.annotate("capture_range", color="blue"):
    runsim.run()
