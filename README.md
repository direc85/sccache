# sccache for Sailfish OS

This package only includes the sccache binary for basic use cases. sccache-dist is not in

With Sailfish SDK, the easiest way to make compiling working is to symlink `sccache/rpm` to `rpm/` and running `sfdk` from the submodule directory instead. Something like this should work:

```
git clone https://github.com/direc85/sccache.git
cd sccache
git submodule update --init --recursive
cd sccache
git checkout -b sfos
cargo vendor > config.toml
ln -s ../rpm rpm
sfdk -c target=SailfishOS-latest-aarch64 build -p
```

The default feature set is built by default. You can set sccache features like this:

```
sfdk build -- --define 'features s3,redis'
