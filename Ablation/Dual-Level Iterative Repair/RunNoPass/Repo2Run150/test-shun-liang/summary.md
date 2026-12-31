# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：系统与项目依赖安装。执行原因：Resolved 135 packages in 37.50s。未进入第二阶段：Execution stopped at a controller, integrity or scope boundary.

- 状态：`provisioning_failed`
- 环境：`unknown`
- 测试：`not_run`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 未执行 (not_run) | — |
| L2 测试收集 | 未执行 (not_run) | — |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L1 导入检查：

```text
Resolved 135 packages in 37.50s
   Building yt2doc @ file:///workspace
Downloading scikit-learn (12.3MiB)
Downloading ctranslate2 (35.9MiB)
Downloading sympy (5.9MiB)
Downloading networkx (1.6MiB)
Downloading jedi (1.5MiB)
Downloading nvidia-cuda-cupti-cu12 (13.2MiB)
Downloading nvidia-nvjitlink-cu12 (20.1MiB)
Downloading nvidia-cufft-cu12 (201.7MiB)
Downloading nvidia-cusolver-cu12 (122.0MiB)
Downloading av (33.1MiB)
Downloading nvidia-cublas-cu12 (346.6MiB)
Downloading pandas (12.1MiB)
Downloading faster-whisper (1.9MiB)
Downloading scipy (39.0MiB)
Downloading setuptools (1.2MiB)
Downloading nvidia-cudnn-cu12 (634.0MiB)
Downloading pycryptodomex (2.2MiB)
Downloading tokenizers (3.4MiB)
Downloading torch (864.4MiB)
Downloading triton (199.8MiB)
Downloading nvidia-cuda-nvrtc-cu12 (23.5MiB)
Downloading brotli (2.8MiB)
Downloading aiohttp (1.2MiB)
Downloading transformers (9.0MiB)
Downloading onnxruntime (12.6MiB)
Downloading nvidia-nccl-cu12 (179.9MiB)
Downloading pydantic-core (2.0MiB)
Downloading ruff (10.4MiB)
Downloading numpy (15.3MiB)
Downloading pygments (1.1MiB)
Downloading mypy (12.0MiB)
Downloading nvidia-cusparse-cu12 (197.8MiB)
Downloading nvidia-curand-cu12 (53.7MiB)
Downloading yt-dlp (3.0MiB)
      Built yt2doc @ file:///workspace
 Downloaded pygments
 Downloaded setuptools
   Building mosestokenizer==1.2.1
   Building docopt==0.6.2
   Building uctools==1.3.0
   Building toolwrapper==2.1.0
 Downloaded aiohttp
      Built docopt==0.6.2
      Built mosestokenizer==1.2.1
      Built uctools==1.3.0
      Built toolwrapper==2.1.0
 Downloaded jedi
 Downloaded networkx
 Downloaded faster-whisper
 Downloaded pydantic-core
 Downloaded pycryptodomex
 Downloaded brotli
 Downloaded yt-dlp
 Downloaded tokenizers
 Downloaded sympy
 Downloaded transformers
 Downloaded ruff
 Downloaded mypy
 Downloaded scikit-learn
 Downloaded onnxruntime
 Downloaded pandas
 Downloaded nvidia-cuda-cupti-cu12
 Downloaded numpy
 Downloaded nvidia-nvjitlink-cu12
 Downloaded nvidia-cuda-nvrtc-cu12
 Downloaded av
 Downloaded ctranslate2
 Downloaded scipy
 Downloaded nvidia-curand-cu12
 Downloaded nvidia-cusolver-cu12
 Downloaded nvidia-nccl-cu12
 Downloaded nvidia-cusparse-cu12
 Downloaded triton
 Downloaded nvidia-cufft-cu12
 Downloaded nvidia-cublas-cu12
 Downloaded nvidia-cudnn-cu12
 Downloaded torch
Prepared 127 packages in 22m 17s
Installed 127 packages in 424ms
 + adapters==1.0.0
 + aiohappyeyeballs==2.4.3
 + aiohttp==3.10.10
 + aiosignal==1.3.1
 + annotated-types==0.7.0
 + anyio==4.6.2.post1
 + asttokens==2.4.1
 + attrs==24.2.0
 + av==12.3.0
 + brotli==1.1.0
 + cached-property==1.5.2
 + certifi==2024.8.30
 + charset-normalizer==3.4.0
 + click==8.1.7
 + coloredlogs==15.0.1
 + ctranslate2==4.4.0
 + decorator==5.1.1
 + distro==1.9.0
 + docopt==0.6.2
 + docstring-parser==0.16
 + emoji==2.14.0
 + executing==2.1.0
 + faster-whisper==1.0.3
 + ffmpeg-python==0.2.0
 + filelock==3.16.1
 + flatbuffers==24.3.25
 + frozenlist==1.4.1
 + fsspec==2024.10.0
 + future==1.0.0
 + h11==0.14.0
 + httpcore==1.0.6
 + httpx==0.27.2
 + huggingface-hub==0.26.1
 + humanfriendly==10.0
 + idna==3.10
 + iniconfig==2.0.0
 + instructor==1.6.3
 + ipython==8.28.0
 + jedi==0.19.1
 + jinja2==3.1.4
 + jiter==0.5.0
 + joblib==1.4.2
 + markdown-it-py==3.0.0
 + markupsafe==3.0.2
 + matplotlib-inline==0.1.7
 + mdurl==0.1.2
 + mosestokenizer==1.2.1
 + mpmath==1.3.0
 + multidict==6.1.0
 + mutagen==1.47.0
 + mypy==1.12.1
 + mypy-extensions==1.0.0
 + networkx==3.4.2
 + numpy==2.1.2
 + nvidia-cublas-cu12==12.4.5.8
 + nvidia-cuda-cupti-cu12==12.4.127
 + nvidia-cuda-nvrtc-cu12==12.4.127
 + nvidia-cuda-runtime-cu12==12.4.127
 + nvidia-cudnn-cu12==9.1.0.70
 + nvidia-cufft-cu12==11.2.1.3
 + nvidia-curand-cu12==10.3.5.147
 + nvidia-cusolver-cu12==11.6.1.9
 + nvidia-cusparse-cu12==12.3.1.170
 + nvidia-nccl-cu12==2.21.5
 + nvidia-nvjitlink-cu12==12.4.127
 + nvidia-nvtx-cu12==12.4.127
 + onnxruntime==1.19.2
 + openai==1.52.0
 + openfile==0.0.7
 + packaging==24.1
 + pandas==2.2.3
 + parso==0.8.4
 + pathvalidate==3.2.1
 + pexpect==4.9.0
 + pluggy==1.5.0
 + prompt-toolkit==3.0.48
 + propcache==0.2.0
 + protobuf==5.28.2
 + ptyprocess==0.7.0
 + pure-eval==0.2.3
 + pycryptodomex==3.21.0
 + pydantic==2.9.2
 + pydantic-core==2.23.4
 + pygments==2.18.0
 + pytest==8.3.3
 + python-dateutil==2.9.0.post0
 + python-slugify==8.0.4
 + pytz==2024.2
 + pyyaml==6.0.2
 + regex==2024.9.11
 + requests==2.32.3
 + rich==13.9.2
 + ruff==0.7.0
 + safetensors==0.4.5
 + scikit-learn==1.5.2
 + scipy==1.14.1
 + setuptools==75.2.0
 + shellingham==1.5.4
 + six==1.16.0
 + skops==0.10.0
 + sniffio==1.3.1
 + stack-data==0.6.3
 + sympy==1.13.1
 + tabulate==0.9.0
 + tenacity==9.0.0
 + text-unidecode==1.3
 + threadpoolctl==3.5.0
 + tokenizers==0.19.1
 + toolwrapper==2.1.0
 + torch==2.5.0
 + tqdm==4.66.5
 + traitlets==5.14.3
 + transformers==4.43.4
 + triton==3.1.0
 + typer==0.12.5
 + typer-slim==0.12.5
 + types-tqdm==4.66.0.20240417
 + typing-extensions==4.12.2
 + tzdata==2024.2
 + uctools==1.3.0
 + urllib3==2.2.3
 + wcwidth==0.2.13
 + websockets==13.1
 + wtpsplit==2.1.0
 + yarl==1.16.0
 + yt-dlp==2024.10.22
 + yt2doc==0.3.2.dev1+g201ec2929.d20261229 (from file:///workspace)

Source integrity check failed; see retained integrity evidence.
```

L2 测试收集：

```text
Resolved 135 packages in 37.50s
   Building yt2doc @ file:///workspace
Downloading scikit-learn (12.3MiB)
Downloading ctranslate2 (35.9MiB)
Downloading sympy (5.9MiB)
Downloading networkx (1.6MiB)
Downloading jedi (1.5MiB)
Downloading nvidia-cuda-cupti-cu12 (13.2MiB)
Downloading nvidia-nvjitlink-cu12 (20.1MiB)
Downloading nvidia-cufft-cu12 (201.7MiB)
Downloading nvidia-cusolver-cu12 (122.0MiB)
Downloading av (33.1MiB)
Downloading nvidia-cublas-cu12 (346.6MiB)
Downloading pandas (12.1MiB)
Downloading faster-whisper (1.9MiB)
Downloading scipy (39.0MiB)
Downloading setuptools (1.2MiB)
Downloading nvidia-cudnn-cu12 (634.0MiB)
Downloading pycryptodomex (2.2MiB)
Downloading tokenizers (3.4MiB)
Downloading torch (864.4MiB)
Downloading triton (199.8MiB)
Downloading nvidia-cuda-nvrtc-cu12 (23.5MiB)
Downloading brotli (2.8MiB)
Downloading aiohttp (1.2MiB)
Downloading transformers (9.0MiB)
Downloading onnxruntime (12.6MiB)
Downloading nvidia-nccl-cu12 (179.9MiB)
Downloading pydantic-core (2.0MiB)
Downloading ruff (10.4MiB)
Downloading numpy (15.3MiB)
Downloading pygments (1.1MiB)
Downloading mypy (12.0MiB)
Downloading nvidia-cusparse-cu12 (197.8MiB)
Downloading nvidia-curand-cu12 (53.7MiB)
Downloading yt-dlp (3.0MiB)
      Built yt2doc @ file:///workspace
 Downloaded pygments
 Downloaded setuptools
   Building mosestokenizer==1.2.1
   Building docopt==0.6.2
   Building uctools==1.3.0
   Building toolwrapper==2.1.0
 Downloaded aiohttp
      Built docopt==0.6.2
      Built mosestokenizer==1.2.1
      Built uctools==1.3.0
      Built toolwrapper==2.1.0
 Downloaded jedi
 Downloaded networkx
 Downloaded faster-whisper
 Downloaded pydantic-core
 Downloaded pycryptodomex
 Downloaded brotli
 Downloaded yt-dlp
 Downloaded tokenizers
 Downloaded sympy
 Downloaded transformers
 Downloaded ruff
 Downloaded mypy
 Downloaded scikit-learn
 Downloaded onnxruntime
 Downloaded pandas
 Downloaded nvidia-cuda-cupti-cu12
 Downloaded numpy
 Downloaded nvidia-nvjitlink-cu12
 Downloaded nvidia-cuda-nvrtc-cu12
 Downloaded av
 Downloaded ctranslate2
 Downloaded scipy
 Downloaded nvidia-curand-cu12
 Downloaded nvidia-cusolver-cu12
 Downloaded nvidia-nccl-cu12
 Downloaded nvidia-cusparse-cu12
 Downloaded triton
 Downloaded nvidia-cufft-cu12
 Downloaded nvidia-cublas-cu12
 Downloaded nvidia-cudnn-cu12
 Downloaded torch
Prepared 127 packages in 22m 17s
Installed 127 packages in 424ms
 + adapters==1.0.0
 + aiohappyeyeballs==2.4.3
 + aiohttp==3.10.10
 + aiosignal==1.3.1
 + annotated-types==0.7.0
 + anyio==4.6.2.post1
 + asttokens==2.4.1
 + attrs==24.2.0
 + av==12.3.0
 + brotli==1.1.0
 + cached-property==1.5.2
 + certifi==2024.8.30
 + charset-normalizer==3.4.0
 + click==8.1.7
 + coloredlogs==15.0.1
 + ctranslate2==4.4.0
 + decorator==5.1.1
 + distro==1.9.0
 + docopt==0.6.2
 + docstring-parser==0.16
 + emoji==2.14.0
 + executing==2.1.0
 + faster-whisper==1.0.3
 + ffmpeg-python==0.2.0
 + filelock==3.16.1
 + flatbuffers==24.3.25
 + frozenlist==1.4.1
 + fsspec==2024.10.0
 + future==1.0.0
 + h11==0.14.0
 + httpcore==1.0.6
 + httpx==0.27.2
 + huggingface-hub==0.26.1
 + humanfriendly==10.0
 + idna==3.10
 + iniconfig==2.0.0
 + instructor==1.6.3
 + ipython==8.28.0
 + jedi==0.19.1
 + jinja2==3.1.4
 + jiter==0.5.0
 + joblib==1.4.2
 + markdown-it-py==3.0.0
 + markupsafe==3.0.2
 + matplotlib-inline==0.1.7
 + mdurl==0.1.2
 + mosestokenizer==1.2.1
 + mpmath==1.3.0
 + multidict==6.1.0
 + mutagen==1.47.0
 + mypy==1.12.1
 + mypy-extensions==1.0.0
 + networkx==3.4.2
 + numpy==2.1.2
 + nvidia-cublas-cu12==12.4.5.8
 + nvidia-cuda-cupti-cu12==12.4.127
 + nvidia-cuda-nvrtc-cu12==12.4.127
 + nvidia-cuda-runtime-cu12==12.4.127
 + nvidia-cudnn-cu12==9.1.0.70
 + nvidia-cufft-cu12==11.2.1.3
 + nvidia-curand-cu12==10.3.5.147
 + nvidia-cusolver-cu12==11.6.1.9
 + nvidia-cusparse-cu12==12.3.1.170
 + nvidia-nccl-cu12==2.21.5
 + nvidia-nvjitlink-cu12==12.4.127
 + nvidia-nvtx-cu12==12.4.127
 + onnxruntime==1.19.2
 + openai==1.52.0
 + openfile==0.0.7
 + packaging==24.1
 + pandas==2.2.3
 + parso==0.8.4
 + pathvalidate==3.2.1
 + pexpect==4.9.0
 + pluggy==1.5.0
 + prompt-toolkit==3.0.48
 + propcache==0.2.0
 + protobuf==5.28.2
 + ptyprocess==0.7.0
 + pure-eval==0.2.3
 + pycryptodomex==3.21.0
 + pydantic==2.9.2
 + pydantic-core==2.23.4
 + pygments==2.18.0
 + pytest==8.3.3
 + python-dateutil==2.9.0.post0
 + python-slugify==8.0.4
 + pytz==2024.2
 + pyyaml==6.0.2
 + regex==2024.9.11
 + requests==2.32.3
 + rich==13.9.2
 + ruff==0.7.0
 + safetensors==0.4.5
 + scikit-learn==1.5.2
 + scipy==1.14.1
 + setuptools==75.2.0
 + shellingham==1.5.4
 + six==1.16.0
 + skops==0.10.0
 + sniffio==1.3.1
 + stack-data==0.6.3
 + sympy==1.13.1
 + tabulate==0.9.0
 + tenacity==9.0.0
 + text-unidecode==1.3
 + threadpoolctl==3.5.0
 + tokenizers==0.19.1
 + toolwrapper==2.1.0
 + torch==2.5.0
 + tqdm==4.66.5
 + traitlets==5.14.3
 + transformers==4.43.4
 + triton==3.1.0
 + typer==0.12.5
 + typer-slim==0.12.5
 + types-tqdm==4.66.0.20240417
 + typing-extensions==4.12.2
 + tzdata==2024.2
 + uctools==1.3.0
 + urllib3==2.2.3
 + wcwidth==0.2.13
 + websockets==13.1
 + wtpsplit==2.1.0
 + yarl==1.16.0
 + yt-dlp==2024.10.22
 + yt2doc==0.3.2.dev1+g201ec2929.d20261229 (from file:///workspace)

Source integrity check failed; see retained integrity evidence.
```

L3 测试执行：

```text
Resolved 135 packages in 37.50s
   Building yt2doc @ file:///workspace
Downloading scikit-learn (12.3MiB)
Downloading ctranslate2 (35.9MiB)
Downloading sympy (5.9MiB)
Downloading networkx (1.6MiB)
Downloading jedi (1.5MiB)
Downloading nvidia-cuda-cupti-cu12 (13.2MiB)
Downloading nvidia-nvjitlink-cu12 (20.1MiB)
Downloading nvidia-cufft-cu12 (201.7MiB)
Downloading nvidia-cusolver-cu12 (122.0MiB)
Downloading av (33.1MiB)
Downloading nvidia-cublas-cu12 (346.6MiB)
Downloading pandas (12.1MiB)
Downloading faster-whisper (1.9MiB)
Downloading scipy (39.0MiB)
Downloading setuptools (1.2MiB)
Downloading nvidia-cudnn-cu12 (634.0MiB)
Downloading pycryptodomex (2.2MiB)
Downloading tokenizers (3.4MiB)
Downloading torch (864.4MiB)
Downloading triton (199.8MiB)
Downloading nvidia-cuda-nvrtc-cu12 (23.5MiB)
Downloading brotli (2.8MiB)
Downloading aiohttp (1.2MiB)
Downloading transformers (9.0MiB)
Downloading onnxruntime (12.6MiB)
Downloading nvidia-nccl-cu12 (179.9MiB)
Downloading pydantic-core (2.0MiB)
Downloading ruff (10.4MiB)
Downloading numpy (15.3MiB)
Downloading pygments (1.1MiB)
Downloading mypy (12.0MiB)
Downloading nvidia-cusparse-cu12 (197.8MiB)
Downloading nvidia-curand-cu12 (53.7MiB)
Downloading yt-dlp (3.0MiB)
      Built yt2doc @ file:///workspace
 Downloaded pygments
 Downloaded setuptools
   Building mosestokenizer==1.2.1
   Building docopt==0.6.2
   Building uctools==1.3.0
   Building toolwrapper==2.1.0
 Downloaded aiohttp
      Built docopt==0.6.2
      Built mosestokenizer==1.2.1
      Built uctools==1.3.0
      Built toolwrapper==2.1.0
 Downloaded jedi
 Downloaded networkx
 Downloaded faster-whisper
 Downloaded pydantic-core
 Downloaded pycryptodomex
 Downloaded brotli
 Downloaded yt-dlp
 Downloaded tokenizers
 Downloaded sympy
 Downloaded transformers
 Downloaded ruff
 Downloaded mypy
 Downloaded scikit-learn
 Downloaded onnxruntime
 Downloaded pandas
 Downloaded nvidia-cuda-cupti-cu12
 Downloaded numpy
 Downloaded nvidia-nvjitlink-cu12
 Downloaded nvidia-cuda-nvrtc-cu12
 Downloaded av
 Downloaded ctranslate2
 Downloaded scipy
 Downloaded nvidia-curand-cu12
 Downloaded nvidia-cusolver-cu12
 Downloaded nvidia-nccl-cu12
 Downloaded nvidia-cusparse-cu12
 Downloaded triton
 Downloaded nvidia-cufft-cu12
 Downloaded nvidia-cublas-cu12
 Downloaded nvidia-cudnn-cu12
 Downloaded torch
Prepared 127 packages in 22m 17s
Installed 127 packages in 424ms
 + adapters==1.0.0
 + aiohappyeyeballs==2.4.3
 + aiohttp==3.10.10
 + aiosignal==1.3.1
 + annotated-types==0.7.0
 + anyio==4.6.2.post1
 + asttokens==2.4.1
 + attrs==24.2.0
 + av==12.3.0
 + brotli==1.1.0
 + cached-property==1.5.2
 + certifi==2024.8.30
 + charset-normalizer==3.4.0
 + click==8.1.7
 + coloredlogs==15.0.1
 + ctranslate2==4.4.0
 + decorator==5.1.1
 + distro==1.9.0
 + docopt==0.6.2
 + docstring-parser==0.16
 + emoji==2.14.0
 + executing==2.1.0
 + faster-whisper==1.0.3
 + ffmpeg-python==0.2.0
 + filelock==3.16.1
 + flatbuffers==24.3.25
 + frozenlist==1.4.1
 + fsspec==2024.10.0
 + future==1.0.0
 + h11==0.14.0
 + httpcore==1.0.6
 + httpx==0.27.2
 + huggingface-hub==0.26.1
 + humanfriendly==10.0
 + idna==3.10
 + iniconfig==2.0.0
 + instructor==1.6.3
 + ipython==8.28.0
 + jedi==0.19.1
 + jinja2==3.1.4
 + jiter==0.5.0
 + joblib==1.4.2
 + markdown-it-py==3.0.0
 + markupsafe==3.0.2
 + matplotlib-inline==0.1.7
 + mdurl==0.1.2
 + mosestokenizer==1.2.1
 + mpmath==1.3.0
 + multidict==6.1.0
 + mutagen==1.47.0
 + mypy==1.12.1
 + mypy-extensions==1.0.0
 + networkx==3.4.2
 + numpy==2.1.2
 + nvidia-cublas-cu12==12.4.5.8
 + nvidia-cuda-cupti-cu12==12.4.127
 + nvidia-cuda-nvrtc-cu12==12.4.127
 + nvidia-cuda-runtime-cu12==12.4.127
 + nvidia-cudnn-cu12==9.1.0.70
 + nvidia-cufft-cu12==11.2.1.3
 + nvidia-curand-cu12==10.3.5.147
 + nvidia-cusolver-cu12==11.6.1.9
 + nvidia-cusparse-cu12==12.3.1.170
 + nvidia-nccl-cu12==2.21.5
 + nvidia-nvjitlink-cu12==12.4.127
 + nvidia-nvtx-cu12==12.4.127
 + onnxruntime==1.19.2
 + openai==1.52.0
 + openfile==0.0.7
 + packaging==24.1
 + pandas==2.2.3
 + parso==0.8.4
 + pathvalidate==3.2.1
 + pexpect==4.9.0
 + pluggy==1.5.0
 + prompt-toolkit==3.0.48
 + propcache==0.2.0
 + protobuf==5.28.2
 + ptyprocess==0.7.0
 + pure-eval==0.2.3
 + pycryptodomex==3.21.0
 + pydantic==2.9.2
 + pydantic-core==2.23.4
 + pygments==2.18.0
 + pytest==8.3.3
 + python-dateutil==2.9.0.post0
 + python-slugify==8.0.4
 + pytz==2024.2
 + pyyaml==6.0.2
 + regex==2024.9.11
 + requests==2.32.3
 + rich==13.9.2
 + ruff==0.7.0
 + safetensors==0.4.5
 + scikit-learn==1.5.2
 + scipy==1.14.1
 + setuptools==75.2.0
 + shellingham==1.5.4
 + six==1.16.0
 + skops==0.10.0
 + sniffio==1.3.1
 + stack-data==0.6.3
 + sympy==1.13.1
 + tabulate==0.9.0
 + tenacity==9.0.0
 + text-unidecode==1.3
 + threadpoolctl==3.5.0
 + tokenizers==0.19.1
 + toolwrapper==2.1.0
 + torch==2.5.0
 + tqdm==4.66.5
 + traitlets==5.14.3
 + transformers==4.43.4
 + triton==3.1.0
 + typer==0.12.5
 + typer-slim==0.12.5
 + types-tqdm==4.66.0.20240417
 + typing-extensions==4.12.2
 + tzdata==2024.2
 + uctools==1.3.0
 + urllib3==2.2.3
 + wcwidth==0.2.13
 + websockets==13.1
 + wtpsplit==2.1.0
 + yarl==1.16.0
 + yt-dlp==2024.10.22
 + yt2doc==0.3.2.dev1+g201ec2929.d20261229 (from file:///workspace)

Source integrity check failed; see retained integrity evidence.
```


评测阶段：`candidate`

- Resolved 135 packages in 37.50s
   Building yt2doc @ file:///workspace
Downloading scikit-learn (12.3MiB)
Downloading ctranslate2 (35.9MiB)
Downloading sympy (5.9MiB)
Downloading networkx (1.6MiB)
Downloading jedi (1.5MiB)
Downloading nvidia-cuda-cupti-cu12 (13.2MiB)
Downloading nvidia-nvjitlink-cu12 (20.1MiB)
Downloading nvidia-cufft-cu12 (201.7MiB)
Downloading nvidia-cusolver-cu12 (122.0MiB)
Downloading av (33.1MiB)
Downloading nvidia-cublas-cu12 (346.6MiB)
Downloading pandas (12.1MiB)
Downloading faster-whisper (1.9MiB)
Downloading scipy (39.0MiB)
Downloading setuptools (1.2MiB)
Downloading nvidia-cudnn-cu12 (634.0MiB)
Downloading pycryptodomex (2.2MiB)
Downloading tokenizers (3.4MiB)
Downloading torch (864.4MiB)
Downloading triton (199.8MiB)
Downloading nvidia-cuda-nvrtc-cu12 (23.5MiB)
Downloading brotli (2.8MiB)
Downloading aiohttp (1.2MiB)
Downloading transformers (9.0MiB)
Downloading onnxruntime (12.6MiB)
Downloading nvidia-nccl-cu12 (179.9MiB)
Downloading pydantic-core (2.0MiB)
Downloading ruff (10.4MiB)
Downloading numpy (15.3MiB)
Downloading pygments (1.1MiB)
Downloading mypy (12.0MiB)
Downloading nvidia-cusparse-cu12 (197.8MiB)
Downloading nvidia-curand-cu12 (53.7MiB)
Downloading yt-dlp (3.0MiB)
      Built yt2doc @ file:///workspace
 Downloaded pygments
 Downloaded setuptools
   Building mosestokenizer==1.2.1
   Building docopt==0.6.2
   Building uctools==1.3.0
   Building toolwrapper==2.1.0
 Downloaded aiohttp
      Built docopt==0.6.2
      Built mosestokenizer==1.2.1
      Built uctools==1.3.0
      Built toolwrapper==2.1.0
 Downloaded jedi
 Downloaded networkx
 Downloaded faster-whisper
 Downloaded pydantic-core
 Downloaded pycryptodomex
 Downloaded brotli
 Downloaded yt-dlp
 Downloaded tokenizers
 Downloaded sympy
 Downloaded transformers
 Downloaded ruff
 Downloaded mypy
 Downloaded scikit-learn
 Downloaded onnxruntime
 Downloaded pandas
 Downloaded nvidia-cuda-cupti-cu12
 Downloaded numpy
 Downloaded nvidia-nvjitlink-cu12
 Downloaded nvidia-cuda-nvrtc-cu12
 Downloaded av
 Downloaded ctranslate2
 Downloaded scipy
 Downloaded nvidia-curand-cu12
 Downloaded nvidia-cusolver-cu12
 Downloaded nvidia-nccl-cu12
 Downloaded nvidia-cusparse-cu12
 Downloaded triton
 Downloaded nvidia-cufft-cu12
 Downloaded nvidia-cublas-cu12
 Downloaded nvidia-cudnn-cu12
 Downloaded torch
Prepared 127 packages in 22m 17s
Installed 127 packages in 424ms
 + adapters==1.0.0
 + aiohappyeyeballs==2.4.3
 + aiohttp==3.10.10
 + aiosignal==1.3.1
 + annotated-types==0.7.0
 + anyio==4.6.2.post1
 + asttokens==2.4.1
 + attrs==24.2.0
 + av==12.3.0
 + brotli==1.1.0
 + cached-property==1.5.2
 + certifi==2024.8.30
 + charset-normalizer==3.4.0
 + click==8.1.7
 + coloredlogs==15.0.1
 + ctranslate2==4.4.0
 + decorator==5.1.1
 + distro==1.9.0
 + docopt==0.6.2
 + docstring-parser==0.16
 + emoji==2.14.0
 + executing==2.1.0
 + faster-whisper==1.0.3
 + ffmpeg-python==0.2.0
 + filelock==3.16.1
 + flatbuffers==24.3.25
 + frozenlist==1.4.1
 + fsspec==2024.10.0
 + future==1.0.0
 + h11==0.14.0
 + httpcore==1.0.6
 + httpx==0.27.2
 + huggingface-hub==0.26.1
 + humanfriendly==10.0
 + idna==3.10
 + iniconfig==2.0.0
 + instructor==1.6.3
 + ipython==8.28.0
 + jedi==0.19.1
 + jinja2==3.1.4
 + jiter==0.5.0
 + joblib==1.4.2
 + markdown-it-py==3.0.0
 + markupsafe==3.0.2
 + matplotlib-inline==0.1.7
 + mdurl==0.1.2
 + mosestokenizer==1.2.1
 + mpmath==1.3.0
 + multidict==6.1.0
 + mutagen==1.47.0
 + mypy==1.12.1
 + mypy-extensions==1.0.0
 + networkx==3.4.2
 + numpy==2.1.2
 + nvidia-cublas-cu12==12.4.5.8
 + nvidia-cuda-cupti-cu12==12.4.127
 + nvidia-cuda-nvrtc-cu12==12.4.127
 + nvidia-cuda-runtime-cu12==12.4.127
 + nvidia-cudnn-cu12==9.1.0.70
 + nvidia-cufft-cu12==11.2.1.3
 + nvidia-curand-cu12==10.3.5.147
 + nvidia-cusolver-cu12==11.6.1.9
 + nvidia-cusparse-cu12==12.3.1.170
 + nvidia-nccl-cu12==2.21.5
 + nvidia-nvjitlink-cu12==12.4.127
 + nvidia-nvtx-cu12==12.4.127
 + onnxruntime==1.19.2
 + openai==1.52.0
 + openfile==0.0.7
 + packaging==24.1
 + pandas==2.2.3
 + parso==0.8.4
 + pathvalidate==3.2.1
 + pexpect==4.9.0
 + pluggy==1.5.0
 + prompt-toolkit==3.0.48
 + propcache==0.2.0
 + protobuf==5.28.2
 + ptyprocess==0.7.0
 + pure-eval==0.2.3
 + pycryptodomex==3.21.0
 + pydantic==2.9.2
 + pydantic-core==2.23.4
 + pygments==2.18.0
 + pytest==8.3.3
 + python-dateutil==2.9.0.post0
 + python-slugify==8.0.4
 + pytz==2024.2
 + pyyaml==6.0.2
 + regex==2024.9.11
 + requests==2.32.3
 + rich==13.9.2
 + ruff==0.7.0
 + safetensors==0.4.5
 + scikit-learn==1.5.2
 + scipy==1.14.1
 + setuptools==75.2.0
 + shellingham==1.5.4
 + six==1.16.0
 + skops==0.10.0
 + sniffio==1.3.1
 + stack-data==0.6.3
 + sympy==1.13.1
 + tabulate==0.9.0
 + tenacity==9.0.0
 + text-unidecode==1.3
 + threadpoolctl==3.5.0
 + tokenizers==0.19.1
 + toolwrapper==2.1.0
 + torch==2.5.0
 + tqdm==4.66.5
 + traitlets==5.14.3
 + transformers==4.43.4
 + triton==3.1.0
 + typer==0.12.5
 + typer-slim==0.12.5
 + types-tqdm==4.66.0.20240417
 + typing-extensions==4.12.2
 + tzdata==2024.2
 + uctools==1.3.0
 + urllib3==2.2.3
 + wcwidth==0.2.13
 + websockets==13.1
 + wtpsplit==2.1.0
 + yarl==1.16.0
 + yt-dlp==2024.10.22
 + yt2doc==0.3.2.dev1+g201ec2929.d20261229 (from file:///workspace)

Source integrity check failed; see retained integrity evidence.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/type-check-lint-integ-tests.yml:mypy runs-on='ubuntu-latest'

停止原因：Execution stopped at a controller, integrity or scope boundary.

双层修复消融已开启。已用 1/10 轮，其中 0 次回复未通过检查。本次构建执行了 1 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
