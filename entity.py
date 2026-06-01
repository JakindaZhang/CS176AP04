'''
Code for an entity in the network. This is where you should implement the
distance-vector algorithm.
'''

import packet

INF = 999

class Entity:
    '''
    Entity that represents a node in the network.

    Each function should be implemented so that the Entity can be instantiated
    multiple times and successfully run a distance-vector routing algorithm.
    '''

    def __init__(self, entity_index, number_entities):
        '''
        This initialization function will be called at the beginning of the
        simulation to setup all entities.

        Arguments:
        - `entity_index`:    The id of this entity.
        - `number_entities`: Number of total entities in the network.

        Return Value: None.
        '''
        # Save state
        self.index = entity_index
        self.number_of_entities = number_entities

        self.costs = [INF] * number_entities
        self.next_hops = [None] * number_entities
        self.neighbors = {}

        self.costs[self.index] = 0
        self.next_hops[self.index] = self.index

    def initialize_costs(self, neighbor_costs):
        '''
        This function will be called at the beginning of the simulation to
        provide a list of neighbors and the costs on those one-hop links.

        Arguments:
        - `neighbor_costs`:  Array of (entity_index, cost) tuples for
                             one-hop neighbors of this entity in this network.

        Return Value: This function should return an array of `Packet`s to be
        sent from this entity (if any) to neighboring entities.
        '''
        for neighbor, cost in neighbor_costs:
            self.neighbors[neighbor] = cost
            self.costs[neighbor] = cost
            self.next_hops[neighbor] = neighbor

        packets = []

        for neighbor in self.neighbors:
            packets.append(packet.Packet(neighbor, self.costs))

        return packets

    def update(self, pkt):
        '''
        This function is called when a packet arrives for this entity.

        Arguments:
        - `pkt`: The incoming packet of type `Packet`.

        Return Value: This function should return an array of `Packet`s to be
        sent from this entity (if any) to neighboring entities.
        '''
        changed = False

        source = pkt.get_source()
        received_costs = pkt.get_costs()

        cost_to_source = self.neighbors[source]

        for dest in range(self.number_of_entities):
            new_cost = cost_to_source + received_costs[dest]

            if new_cost < self.costs[dest]:
                self.costs[dest] = new_cost
                self.next_hops[dest] = source
                changed = True

        if changed:
            packets = []

            for neighbor in self.neighbors:
                packets.append(packet.Packet(neighbor, self.costs))

            return packets

        return []
    def get_all_costs(self):
        '''
        This function is used by the simulator to retrieve the calculated routes
        and costs from an entity. This is most useful at the end of the
        simulation to collect the resulting routing state.

        Return Value: This function should return an array of (next_hop, cost)
        tuples for _every_ entity in the network based on the entity's current
        understanding of those costs. The array should be sorted such that the
        first element of the array is the next hop and cost to entity index 0,
        second element is to entity index 1, etc.
        '''
        result = []

        for dest in range(self.number_of_entities):
            next_hop = self.next_hops[dest]

            if next_hop is None:
                next_hop = dest

            result.append((next_hop, self.costs[dest]))

        return result
    def forward_next_hop(self, destination):
        '''
        Return the best next hop for a packet with the given destination.

        Arguments:
        - `destination`: The final destination of the packet.

        Return Value: The index of the best neighboring entity to use as the
        next hop.
        '''
'''
Code for an entity in the network. This is where you should implement the
distance-vector algorithm.
'''

import packet

INF = 999

class Entity:
    '''
    Entity that represents a node in the network.

    Each function should be implemented so that the Entity can be instantiated
    multiple times and successfully run a distance-vector routing algorithm.
    '''

    def __init__(self, entity_index, number_entities):
        '''
        This initialization function will be called at the beginning of the
        simulation to setup all entities.

        Arguments:
        - `entity_index`:    The id of this entity.
        - `number_entities`: Number of total entities in the network.

        Return Value: None.
        '''
        # Save state
        self.index = entity_index
        self.number_of_entities = number_entities

        self.costs = [INF] * number_entities
        self.next_hops = [None] * number_entities
        self.neighbors = {}

        self.costs[self.index] = 0
        self.next_hops[self.index] = self.index

    def initialize_costs(self, neighbor_costs):
        '''
        This function will be called at the beginning of the simulation to
        provide a list of neighbors and the costs on those one-hop links.

        Arguments:
        - `neighbor_costs`:  Array of (entity_index, cost) tuples for
                             one-hop neighbors of this entity in this network.

        Return Value: This function should return an array of `Packet`s to be
        sent from this entity (if any) to neighboring entities.
        '''
        for neighbor, cost in neighbor_costs:
            self.neighbors[neighbor] = cost
            self.costs[neighbor] = cost
            self.next_hops[neighbor] = neighbor

        packets = []

        for neighbor in self.neighbors:
            packets.append(packet.Packet(neighbor, self.costs))

        return packets

    def update(self, pkt):
        '''
        This function is called when a packet arrives for this entity.

        Arguments:
        - `pkt`: The incoming packet of type `Packet`.

        Return Value: This function should return an array of `Packet`s to be
        sent from this entity (if any) to neighboring entities.
        '''
        changed = False

        source = pkt.get_source()
        received_costs = pkt.get_costs()

        cost_to_source = self.neighbors[source]

        for dest in range(self.number_of_entities):
            new_cost = cost_to_source + received_costs[dest]

            if new_cost < self.costs[dest]:
                self.costs[dest] = new_cost
                self.next_hops[dest] = source
                changed = True

        if changed:
            packets = []

            for neighbor in self.neighbors:
                packets.append(packet.Packet(neighbor, self.costs))

            return packets

        return []
    def get_all_costs(self):
        '''
        This function is used by the simulator to retrieve the calculated routes
        and costs from an entity. This is most useful at the end of the
        simulation to collect the resulting routing state.

        Return Value: This function should return an array of (next_hop, cost)
        tuples for _every_ entity in the network based on the entity's current
        understanding of those costs. The array should be sorted such that the
        first element of the array is the next hop and cost to entity index 0,
        second element is to entity index 1, etc.
        '''
        result = []

        for dest in range(self.number_of_entities):
            next_hop = self.next_hops[dest]

            if next_hop is None:
                next_hop = dest

            result.append((next_hop, self.costs[dest]))

        return result
    def forward_next_hop(self, destination):
        '''
        Return the best next hop for a packet with the given destination.

        Arguments:
        - `destination`: The final destination of the packet.

        Return Value: The index of the best neighboring entity to use as the
        next hop.
        '''
        return self.next_hops[destination]