---
title: "Thực hành: khối lượng từ các muon của CMS"
source: content/R1-special-relativity/09-collisions-and-decays/06-cld-dimuon-lab.md
source_hash: "4cb67ab5"
translator: agent
reviewed_by: ""
---

Phổ ở đầu chương đến từ 100 000 con số mà CMS đã tính. Bài thực hành này tính lại chúng từ các động lượng, tìm hạt J/ψ và hạt Z, trừ phông dưới mỗi đỉnh, rồi so các tâm với giá trị của Nhóm Dữ liệu Hạt.

::: lab lab:cld-dimuons (Khối lượng từ các muon của CMS) {kind=data data=cms-dimuons}
*Mục tiêu.* Tính khối lượng bất biến của các cặp muon từ năng lượng và động lượng của chúng. Tìm hạt J/ψ và hạt Z, rồi so khối lượng của chúng với giá trị của Nhóm Dữ liệu Hạt.

*Dữ liệu.* Bộ dữ liệu `cms-dimuons` gồm hai tệp lấy từ bản ghi 545 của Cổng Dữ liệu Mở CERN [@mccauley2017]. Tệp `masses.csv` chứa khối lượng bất biến của cả 100 000 cặp, còn tệp `events.csv` chứa 4000 sự kiện đầu tiên của bản ghi, với năng lượng và động lượng của từng muon. Bộ dữ liệu `pdg-masses` chứa khối lượng của 20 hạt theo Nhóm Dữ liệu Hạt [@navas2024].

Các sự kiện này không phải là một mẫu công bằng của những gì các va chạm đã tạo ra. Các bộ kích hoạt quyết định va chạm nào được CMS ghi lại, và chúng giữ các cặp có một số khối lượng dễ hơn các khối lượng khác. Sau đó CERN giữ các sự kiện có hai muon trái dấu và khối lượng bất biến từ \qty{0.3}{GeV} đến \qty{300}{GeV}. Vì thế số sự kiện trong một đỉnh đếm những phân rã đã lọt qua chuỗi lựa chọn này. Chiều cao của các đỉnh J/ψ và Z không phải là tần suất mà máy va chạm tạo ra các hạt này, và tỉ số của chúng không phải là tỉ số của các tần suất.

*Phương pháp.* (1) Với mỗi muon trong `events.csv`, tính $E^2 - |\mathbf{p}c|^2$ theo $\unit{GeV^2}$. (2) Với mỗi sự kiện, tính khối lượng bằng @eq:cld-invariant-mass,
$$ Mc^2 = \sqrt{(E_1 + E_2)^2 - |\mathbf{p}_1 c + \mathbf{p}_2 c|^2} , $$
rồi so với cột `M`. (3) Vẽ biểu đồ tần số của `masses.csv` với các khoảng có độ rộng bằng nhau theo $\log M$, như ở @fig:cld-opening, và tìm các đỉnh. (4) Với hạt J/ψ, đếm $N$ sự kiện trong cửa sổ từ \qty{3.0}{GeV} đến \qty{3.2}{GeV}. Đếm thêm các sự kiện trong hai dải bên, từ \qty{2.8}{GeV} đến \qty{2.9}{GeV} và từ \qty{3.3}{GeV} đến \qty{3.4}{GeV}. (5) Trừ phông và tìm tâm của đỉnh cùng độ bất định của nó, như trình bày dưới đây. (6) Làm tương tự với hạt Z, với cửa sổ từ \qty{86}{GeV} đến \qty{96}{GeV} và các dải bên từ \qty{76}{GeV} đến \qty{81}{GeV} và từ \qty{101}{GeV} đến \qty{106}{GeV}. Dùng `events.csv` trước, rồi `masses.csv`, và so mỗi tâm với `pdg-masses`.

*Phông.* Không phải mọi cặp trong cửa sổ đều đến từ hạt cần tìm. Các cặp từ những nguồn khác trải đều trên mọi khối lượng, và một số cũng rơi vào cửa sổ. Các dải bên nằm cách xa đỉnh, nên chủ yếu chúng chỉ cho thấy phông này. Gộp lại, chúng rộng bằng cửa sổ, nên nếu phông phẳng thì số đếm $N_\mathrm{b}$ của chúng là ước lượng của phông trong cửa sổ. Khi đó đỉnh chứa $N_\mathrm{s} = N - N_\mathrm{b}$ sự kiện. Một phông phẳng có giá trị trung bình ở giữa cửa sổ, tại $M_\mathrm{c}$, nên tổng các khối lượng trong cửa sổ có một phần $N_\mathrm{b} M_\mathrm{c}$ đến từ phông. Trừ phần đó đi rồi chia cho $N_\mathrm{s}$:

$$
\bar{M}_\mathrm{s} = \frac{\sum M - N_\mathrm{b} M_\mathrm{c}}{N_\mathrm{s}} .
$$ {#eq:cld-side-band}

Độ rộng $\sigma$ của đỉnh được tính theo cách tương tự từ tổng bình phương các khối lượng.

*Độ bất định.* Mỗi sự kiện của đỉnh là một lần rút từ một đường hình chuông có độ rộng $\sigma$. Giá trị trung bình của $N_\mathrm{s}$ lần rút như thế dao động quanh tâm thật một lượng

$$
\delta \bar{M}_\mathrm{s} = \frac{\sigma}{\sqrt{N_\mathrm{s}}} .
$$ {#eq:cld-peak-error}

Tâm được biết chính xác hơn nhiều so với độ rộng của đỉnh: chính xác hơn bốn lần với 16 sự kiện, một trăm lần với 10 000 sự kiện. Phông làm độ bất định này lớn thêm, vì bản thân $N_\mathrm{b}$ cũng là một số đếm có dao động. Với hạt Z trong `events.csv`, @eq:cld-peak-error cho \qty{0.16}{GeV}, còn phép khớp ở dưới, có tính cả phông, cho \qty{0.20}{GeV}.

*Kết quả.* Bước (1) cho trung vị $\qty{0.011164}{GeV^2}$, nên $mc^2 = \qty{0.10566}{GeV}$, đúng khối lượng của muon. Điều này kiểm tra phép tính của tệp, không kiểm tra khối lượng. Bộ dò vết chỉ đo động lượng của muon, và năng lượng của nó phải tính từ động lượng và khối lượng đã biết. Với 39 trong số 8000 muon, hiệu này âm, vì các cột chỉ giữ bốn chữ số thập phân, mà $E^2$ và $|\mathbf{p}c|^2$ lại gần bằng nhau.

Bước (2) khớp với cột `M` ở cả 4000 sự kiện, sai lệch không quá \qty{0.017}{GeV}. Các sai lệch lớn nhất nằm dưới \qty{3.5}{GeV}, nơi khối lượng nhỏ còn động lượng có thể lớn.

Các dải bên của J/ψ hầu như không chứa sự kiện nào của nó. Hạt Z rộng hơn, và đường cong của @eq:cld-bw có đuôi dài: từ 2 đến 3 phần trăm số sự kiện Z rơi vào hai dải bên của nó. Chúng bị tính là phông, nên $N_\mathrm{s}$ nhỏ đi đúng chừng ấy, nhưng chúng nằm ở cả hai phía nên hầu như không làm dịch tâm. Cửa sổ từ \qty{86}{GeV} đến \qty{96}{GeV} cũng cắt đỉnh ở cách tâm khoảng $2{,}4\sigma$, và phép cắt này nâng giá trị trung bình lên khoảng \qty{0.02}{GeV}, về phía giá trị của Nhóm Dữ liệu Hạt. Không hiệu ứng nào giải thích được khoảng chênh của hạt Z ở dưới đây.

Biểu đồ tần số ở bước (3) cho thấy các đỉnh của @fig:cld-opening. Các bước (4) đến (6) cho các số sau:

| đỉnh | tệp | $N$ | $N_\mathrm{b}$ | $N_\mathrm{s}$ | $\sigma$ (GeV) | $\bar{M}_\mathrm{s} c^2$ (GeV) | Nhóm Dữ liệu Hạt (GeV) |
|---|---|---|---|---|---|---|---|
| J/ψ | `events.csv` | 184 | 9 | 175 | 0,032 | $3{,}0948 \pm 0{,}0024$ | 3,0969 |
| J/ψ | `masses.csv` | 7279 | 608 | 6671 | 0,032 | $3{,}0927 \pm 0{,}0004$ | 3,0969 |
| Z | `events.csv` | 163 | 7 | 156 | 1,98 | $91{,}04 \pm 0{,}16$ | 91,188 |
| Z | `masses.csv` | 4454 | 311 | 4143 | 2,00 | $90{,}812 \pm 0{,}031$ | 91,188 |

Với 4000 sự kiện, cả hai tâm đều khớp với giá trị của Nhóm Dữ liệu Hạt trong phạm vi một độ bất định. Với cả 100 000 sự kiện, độ bất định nhỏ đi 6 lần với J/ψ và 5 lần với Z. Khi đó J/ψ nằm dưới giá trị của Nhóm Dữ liệu Hạt \qty{4.2}{MeV}, gấp 11 lần độ bất định \qty{0.39}{MeV} của nó. Hạt Z nằm dưới \qty{0.38}{GeV}, gấp 12 lần độ bất định của nó. Một độ dịch nhỏ chung cho mọi sự kiện chỉ lộ ra khi $1/\sqrt{N}$ đã làm độ bất định nhỏ hơn độ dịch. @sec:cld-peaks nêu hai nguyên nhân: các photon do muon phát ra, và các động lượng chưa được hiệu chuẩn cho một phép đo.

*So sánh.* Chương trình mô phỏng `invmass` lặp lại các bước (2) đến (6), nhưng dùng phép khớp thay cho các dải bên. Nó đếm các khối lượng trong các khoảng rộng \qty{20}{MeV} từ \qty{2.8}{GeV} đến \qty{3.4}{GeV}, và rộng \qty{1}{GeV} từ \qty{76}{GeV} đến \qty{106}{GeV}. Sau đó nó khớp một đường hình chuông trên một phông thẳng, với số đếm của mỗi khoảng dao động theo phân bố Poisson. Với `events.csv`, nó tìm thấy J/ψ tại $\qty{3.0948}{GeV} \pm \qty{0.0026}{GeV}$ và Z tại $\qty{91.03}{GeV} \pm \qty{0.20}{GeV}$, cả hai đều cách giá trị của Nhóm Dữ liệu Hạt không quá một độ bất định. Với `masses.csv`, nó tìm thấy $\qty{3.0934}{GeV} \pm \qty{0.0004}{GeV}$ và $\qty{90.81}{GeV} \pm \qty{0.04}{GeV}$, thấp hơn lần lượt 8 và 10 độ bất định. Độ bất định của phép khớp lớn hơn một chút so với @eq:cld-peak-error, vì phép khớp còn tính cả dao động của phông.

Hãy thử các khoảng khác ở bước (3), hoặc trong `invmass` với các cờ `-lo`, `-hi` và `-width`. Với các khoảng rộng \qty{1}{MeV} quanh \qty{3.1}{GeV}, đỉnh J/ψ có hẹp lại không? Điều gì quyết định độ rộng của nó?
:::
