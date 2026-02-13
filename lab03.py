# pyright: strict

from __future__ import annotations
from dataclasses import dataclass
from enum import StrEnum, auto
from random import Random
from typing import Protocol


class MoleState(StrEnum):
    INACTIVE = 'inactive'
    ACTIVE = 'active'
    HIT = 'hit'


class Mole(Protocol):
    _state: MoleState
    _active_turns: int
    _hit_points: int

    @property
    def base_hit_points(self) -> int:
        ...
    @property
    def base_turns_Active(self) -> int:
        ...
    @property
    def points(self) -> int:
        ...
    @property
    def state(self) -> MoleState:
        ...
    def spawn(self) -> None:
        ...
    def pop_up(self) -> None:
        ...
    def hide(self) -> None:
        ...
    def receive_hit(self) -> int:
        ...
    def update_next_turn_state(self) -> None:
        ...

class Hammer(Protocol):
    power: int
    width: int

class SimpleMole:

class SimpleHammer:
    def __init__(self) -> None:
        self.power: int = 1
        self.width: int =1

class FastMole:
class ToughMole:
class PoisonedMole:
class ScaredyMole:


class WhacAMoleModel:
    self._config = config
    self._hammer = hammer
    self._turn: int = 1
    self._moles: List[Mole] = []
    self._total_points: int = 0
    self._is_game_over: bool = False

    @property
    def moles

    @property
    def current_turn

    @property
    def total_points

    @property
    def is_game_over

    def process_hit
    
    def start_turn
    
    def finish_turn

class WhacMoleConfig:
    def mole_counts

    def turns

    def rng




class WhacAMoleView:
    def ask_for_hole_to_hit(self):
        return int(input('Enter the hole you want to whack'
                         ' (0-indexed): '))

    def display_turn(self, model: WhacAMoleModel):
        print(f'Turn {model.current_turn}')
        print(f'Points: {model.points}')
        print(' '.join([self._display_mole(mole) for mole in model.moles]))
        # print(' '.join([str(i) for i in range(len(model.moles))]))

    def _display_mole(self, mole: Mole) -> str:
        match mole.state:
            case MoleState.INACTIVE:
                return '_'
            case MoleState.HIT:
                return 'x'
            case MoleState.ACTIVE:
                return '🟤'
            case _:
                raise ValueError


class WhacAMoleController:
    def __init__(self, model: WhacAMoleModel, view: WhacAMoleView):
        self._model = model
        self._view = view

    def start(self):
        model = self._model
        view = self._view

        while not model.is_game_over:
            model.start_turn()
            view.display_turn(model)
            idx = view.ask_for_hole_to_hit()
            model.process_hit(idx)
            view.display_turn(model)
            model.finish_turn()
