#define PY_SSIZE_T_CLEAN
#include <Python.h>

static PyObject* answer(PyObject* self, PyObject* args) {
    return PyLong_FromLong(42);
}

static PyObject* add(PyObject* self, PyObject* args) {
    long a, b;
    if (!PyArg_ParseTuple(args, "ll", &a, &b))
        return NULL;
    return PyLong_FromLong(a + b);
}

// NEW: dot product of two Python lists of floats.
static PyObject* dot(PyObject* self, PyObject* args) {
    PyObject *a_obj, *b_obj;
    // "OO" = two arguments, handed to us as raw Python objects (NO conversion).
    // We need the list objects themselves so we can walk their contents.
    if (!PyArg_ParseTuple(args, "OO", &a_obj, &b_obj))
        return NULL;

    // Get fast access to each list's internal C array of items.
    // PySequence_Fast gives us a NEW reference -> we must release it later.
    PyObject* a = PySequence_Fast(a_obj, "arg 1 must be a list or tuple");
    if (!a) return NULL;
    PyObject* b = PySequence_Fast(b_obj, "arg 2 must be a list or tuple");
    if (!b) { Py_DECREF(a); return NULL; }          // release 'a' before bailing

    Py_ssize_t n = PySequence_Fast_GET_SIZE(a);
    if (n != PySequence_Fast_GET_SIZE(b)) {
        Py_DECREF(a); Py_DECREF(b);
        PyErr_SetString(PyExc_ValueError, "lists must have equal length");
        return NULL;
    }

    PyObject** ai = PySequence_Fast_ITEMS(a);       // C array of PyObject* (boxed floats)
    PyObject** bi = PySequence_Fast_ITEMS(b);
    double acc = 0.0;
    for (Py_ssize_t i = 0; i < n; ++i)
        acc += PyFloat_AsDouble(ai[i]) * PyFloat_AsDouble(bi[i]);  // unbox each, multiply

    Py_DECREF(a); Py_DECREF(b);                     // give back what we borrowed
    if (PyErr_Occurred()) return NULL;              // e.g. a non-numeric element
    return PyFloat_FromDouble(acc);
}

// NEW: dot product over raw contiguous doubles — the numpy trick.
static PyObject* dot_buffer(PyObject* self, PyObject* args) {
    PyObject *a_obj, *b_obj;
    if (!PyArg_ParseTuple(args, "OO", &a_obj, &b_obj))
        return NULL;

    // Ask each object for a raw view of its memory (the "buffer protocol").
    // Fills a Py_buffer with: .buf (pointer), .len (bytes), .format (element type).
    Py_buffer a, b;
    if (PyObject_GetBuffer(a_obj, &a, PyBUF_FORMAT | PyBUF_C_CONTIGUOUS) < 0)
        return NULL;
    if (PyObject_GetBuffer(b_obj, &b, PyBUF_FORMAT | PyBUF_C_CONTIGUOUS) < 0) {
        PyBuffer_Release(&a);
        return NULL;
    }

    // The bytes are only meaningful if they really are C doubles ('d').
    if (!a.format || a.format[0] != 'd' || !b.format || b.format[0] != 'd') {
        PyBuffer_Release(&a); PyBuffer_Release(&b);
        PyErr_SetString(PyExc_TypeError, "expected buffers of doubles, e.g. array('d', ...)");
        return NULL;
    }
    if (a.len != b.len) {
        PyBuffer_Release(&a); PyBuffer_Release(&b);
        PyErr_SetString(PyExc_ValueError, "buffers must have equal length");
        return NULL;
    }

    const double* pa = (const double*)a.buf;   // reinterpret raw bytes as doubles
    const double* pb = (const double*)b.buf;
    Py_ssize_t n = a.len / (Py_ssize_t)sizeof(double);
    double acc = 0.0;
    for (Py_ssize_t i = 0; i < n; ++i)
        acc += pa[i] * pb[i];                  // NO Python here — pure machine code

    PyBuffer_Release(&a);                       // release the memory views (like Py_DECREF)
    PyBuffer_Release(&b);
    return PyFloat_FromDouble(acc);
}

static PyMethodDef methods[] = {
    {"answer",     answer,     METH_NOARGS,  "Return the answer, 42."},
    {"add",        add,        METH_VARARGS, "Add two integers."},
    {"dot",        dot,        METH_VARARGS, "Dot product of two lists of floats."},
    {"dot_buffer", dot_buffer, METH_VARARGS, "Dot product over raw double buffers (the numpy way)."},
    {NULL, NULL, 0, NULL}
};

static struct PyModuleDef module = {
    PyModuleDef_HEAD_INIT, "hello", "My first C++ extension.", -1, methods
};

PyMODINIT_FUNC PyInit_hello(void) {
    return PyModule_Create(&module);
}
