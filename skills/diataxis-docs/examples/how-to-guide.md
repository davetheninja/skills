> Example page. `snapdir` is a made-up tool that saves copies of a folder.

# How to snapshot a folder every night

This guide shows you how to save a folder on a schedule with cron. You need `snapdir` 2.0 or newer, and permission to edit your crontab.

1. Check that a snapshot works by hand:

   ```sh
   snapdir save ~/projects
   ```

2. Open your crontab with `crontab -e`, and add a line that runs at 02:00:

   ```text
   0 2 * * * snapdir save ~/projects --quiet
   ```

   If cron cannot find `snapdir`, use the full path that `which snapdir` prints.

3. If disk space is tight, add `--keep 14` to delete all but the newest 14 snapshots.

4. The next morning, check that it ran:

   ```sh
   snapdir list ~/projects
   ```

   The newest snapshot should be from 02:00.

## Related

- [Command reference](reference.md): every option for `save`
- [Why snapshots are never edited](explanation.md)
