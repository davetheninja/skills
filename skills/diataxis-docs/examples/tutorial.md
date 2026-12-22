> Example page. `snapdir` is a made-up tool that saves copies of a folder.

# Save and restore your first snapshot

In this tutorial, we will save a copy of a folder, break a file in it, and get the file back.

You need `snapdir` 2.0 installed.

## Make a folder to practise on

```sh
mkdir garden && cd garden
echo "Plant the beans" > notes.txt
```

## Save a snapshot

```sh
snapdir save
```

The output should look something like this:

```text
Saved snapshot 1 (1 file)
```

Notice the number. Every snapshot gets one, and we will use it to go back.

## Break the file

```sh
echo "oops" > notes.txt
cat notes.txt
```

The note about the beans is gone.

## Bring it back

```sh
snapdir restore 1
cat notes.txt
```

```text
Plant the beans
```

## What you have done

You have saved a folder, damaged it and recovered it. Next, [schedule snapshots](how-to-guide.md) of a folder you care about, or read [why snapshots are never edited](explanation.md).
