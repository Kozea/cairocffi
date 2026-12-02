import math

import numpy
import pytest

import cairocffi as cairo


def test_numpy():
    data = numpy.zeros((200, 200, 4), dtype=numpy.uint8)
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, 200, 200, data=data)
    cr = cairo.Context(surface)
    cr.set_source_rgb(1.0, 1.0, 1.0)
    cr.paint()
    cr.arc(100, 100, 80, 0, 2*math.pi)
    cr.set_line_width(3)
    cr.set_source_rgb(1.0, 0.0, 0.0)
    cr.stroke()


def test_numpy_uint32():
    data = numpy.zeros((48, 64), dtype=numpy.uint32)
    surface = cairo.ImageSurface.create_for_data(
        data, cairo.FORMAT_ARGB32, 64, 48)
    cr = cairo.Context(surface)
    cr.set_source_rgb(1.0, 1.0, 1.0)
    cr.paint()
    surface.flush()
    assert numpy.all(data == 0xFFFFFFFF)

    small_data = numpy.zeros((48, 64), dtype=numpy.uint8)
    with pytest.raises(ValueError):
        cairo.ImageSurface.create_for_data(
            small_data, cairo.FORMAT_ARGB32, 64, 48)
