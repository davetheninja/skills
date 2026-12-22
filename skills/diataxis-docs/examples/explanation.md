> Example page. `snapdir` is a made-up tool that saves copies of a folder.

# Why snapshots are never edited

Once `snapdir` has saved a snapshot, nothing changes it. You can delete one, but you can't add a forgotten file to it. People ask for that often, so this page sets out the reasons.

## A snapshot is only useful if you can trust it

You reach for a snapshot when something has gone wrong. At that point you need to know that it holds what the folder held at that moment. If snapshots could be edited, you would first have to find out whether this one had been.

It is the same reason accountants correct a ledger with a new entry instead of rubbing out an old one.

## What it costs

Saving again after a small mistake leaves two nearly identical snapshots. Files that haven't changed are stored once, so the second one takes little space, but the list does get longer.

## The alternative we rejected

We considered a short window in which a new snapshot could still be changed. It would suit people who notice a mistake straight away. We decided against it because "never changes" is easier to rely on than "never changes after ten minutes".

## Related

- [How to snapshot a folder every night](how-to-guide.md)
- [Command reference](reference.md)
