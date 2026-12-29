# Long-run token model

Assumed values, not measurements. The program compares continuing a conversation as it is with keeping a short dated record, for one matter, one year, and mixtures of conversation lengths. It is described in Sections 5 to 7 of [Asking again, or asking with three terms and a dated record?](../docs/asking-again-or-with-a-record-v1.en.pdf).

```
python3 model.py                  # Tables 3 to 6
python3 -m unittest test_model    # checks of the closed form and of the turns given in the text
```

The values are the fields of the class `P`. Changing them and reporting which conclusions change is welcome: [Issues](https://github.com/dv9m59gnz8-cyber/wave-core-theory/issues). MIT License.
