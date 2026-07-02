#    Licensed under the Apache License, Version 2.0 (the "License"); you may
#    not use this file except in compliance with the License. You may obtain
#    a copy of the License at
#
#         http://www.apache.org/licenses/LICENSE-2.0
#
#    Unless required by applicable law or agreed to in writing, software
#    distributed under the License is distributed on an "AS IS" BASIS, WITHOUT
#    WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the
#    License for the specific language governing permissions and limitations
#    under the License.


from oslo_config import cfg

from neutron._i18n import _


L3_FIP_INDIRECT_OPTS = [
    cfg.IntOpt('max_indirect_fip_hops', default=0, min=0,
               help=_('Maximum number of intermediate routers between a fixed '
                      'IP subnet and the router that owns the floating IP '
                      'external network, when the fixed IP subnet is not '
                      'directly connected to that gateway router. '
                      '``0`` (the default) disables indirect floating IPs '
                      'entirely: a floating IP can only be associated when a '
                      'single router owns both the internal subnet interface '
                      'and the external gateway, preserving the historical '
                      'behaviour. A value of ``1`` allows the gateway router '
                      'to be reached across one transit network (one '
                      'intermediate router), ``2`` across two, and so on. The '
                      'hosting router is selected by walking router-interface '
                      'subnet adjacency outward from the fixed IP subnet, '
                      'bounded by this hop count, to a router with a gateway '
                      'on the floating IP external network; if more than one '
                      'such gateway router is reachable within the bound the '
                      'association is rejected rather than guessed. This '
                      'supports VPC topologies where gateway routers reach '
                      'tenant subnets across a transit network. NOTE: a '
                      'non-zero value only relaxes the control-plane '
                      'association - it selects a hosting router but does NOT '
                      'guarantee a working datapath. Reachability still '
                      'requires the operator to configure routes on every '
                      'router in the path; and unlike a directly-connected '
                      'floating IP, the intermediate routers/interfaces are '
                      'not protected against removal, so changing them can '
                      'silently break the floating IP. Keeping this small '
                      'bounds the topological blast radius (for example a '
                      'peered VPC or a redundant gateway several hops away '
                      'cannot be pulled into the search and turn every '
                      'association ambiguous).')),
]


def register_db_l3_fip_indirect_opts(conf=cfg.CONF):
    conf.register_opts(L3_FIP_INDIRECT_OPTS)
