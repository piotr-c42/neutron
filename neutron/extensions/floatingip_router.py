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

from neutron_lib.api import extensions as api_extensions


ALIAS = 'floating-ip-router'

# Make the floating IP ``router_id`` settable. It is normally a read-only,
# computed attribute (the router that connects the fixed IP subnet to the
# floating IP external network). With this extension a privileged caller (for
# example a VPC controller) may name the hosting router explicitly when the
# floating IP is associated, for topologies where the fixed IP subnet is
# reached across a transit network and no single router owns both ends.
EXTENDED_ATTRIBUTES_2_0 = {
    'floatingips': {
        'router_id': {
            'allow_post': True,
            'allow_put': True,
            'validate': {'type:uuid_or_none': None},
            'default': None,
            'is_filter': True,
            'is_sort_key': True,
            'is_visible': True,
            'enforce_policy': True,
        },
    },
}


class Floatingip_router(api_extensions.ExtensionDescriptor):
    """Extension that allows the hosting router of a floating IP to be set."""

    @classmethod
    def get_name(cls):
        return "Floating IP hosting router"

    @classmethod
    def get_alias(cls):
        return ALIAS

    @classmethod
    def get_description(cls):
        return ("Allows the router that hosts a floating IP's NAT to be "
                "specified explicitly (router_id) when the floating IP is "
                "associated, instead of being inferred from a directly "
                "connected router. Intended for VPC topologies where the "
                "fixed IP subnet is reached across a transit network.")

    @classmethod
    def get_updated(cls):
        return "2026-06-26T00:00:00-00:00"

    def get_required_extensions(self):
        # The floatingips resource is defined by the l3 (``router``) extension;
        # it must be processed first so this extension can make the existing
        # ``router_id`` attribute settable.
        return ['router']

    def get_extended_resources(self, version):
        if version == "2.0":
            return EXTENDED_ATTRIBUTES_2_0
        return {}

    def update_attributes_map(self, attributes):
        super().update_attributes_map(
            attributes, extension_attrs_map=EXTENDED_ATTRIBUTES_2_0)
