---
title: Các quan niệm sai
source: content/M2-oscillations-and-waves/09-fourier-analysis/07-fou-misconceptions.md
source_hash: "b2eb0c8f"
translator: agent:e1ch03
reviewed_by: ""
---

Mỗi khối dưới đây nêu một [ý tưởng sai]{.idx key="quan niệm sai!về phân tích Fourier"} hay gặp, giải thích vì sao nó có vẻ đúng, và đưa ra phần vật lí thay thế nó.

::: misconception mis:fou-pitch-tallest (Độ cao của một âm thanh là tần số của đỉnh cao nhất)
*Quan niệm.* Một phổ có nhiều đỉnh, còn tai nghe thấy một nốt. Nốt đó hẳn là đỉnh mạnh nhất, vì phần lớn âm thanh nằm ở đó.

*Vì sao có vẻ đúng.* Với một tiếng huýt sáo hay một âm thoa, phổ có một vạch, và tần số của nó là độ cao. Một máy lên dây tìm đỉnh cao nhất hoạt động tốt với các âm thanh này.

*Vật lí.* Độ cao của một âm thanh có hoạ âm là khoảng cách $f_1$ giữa các vạch của nó, tần số mà sóng lặp lại. Vạch cao nhất là hoạ âm nằm gần một formant nhất, như @sec:fou-voice cho thấy, và với nguyên âm của hod ở \qty{122}{Hz} đó là vạch 6, ở \qty{734}{Hz} (@fig:fou-lab-vowels). Độ cao vẫn còn khi vạch 1 vắng mặt: điện thoại không truyền gì dưới khoảng \qty{300}{Hz}, vậy mà giọng một người đàn ông qua điện thoại vẫn có độ cao thấp. Đây là lí do @ex:fou-pitch và @lab:fou-voice-spectrum đọc độ cao từ vạch 10, không từ đỉnh cao nhất.
:::

::: misconception mis:fou-spectrum-time (Một phổ cho thấy mỗi âm thanh xảy ra khi nào)
*Quan niệm.* Phổ của một bản ghi một giai điệu cho thấy các nốt, nên nó cũng cho thấy thứ tự mà các nốt được chơi.

*Vì sao có vẻ đúng.* Phổ đồ của @sec:fou-spectrogram cho thấy cả tần số lẫn thời gian, và nó được làm từ các phổ.

*Vật lí.* Một phổ cho biên độ của mỗi tần số trên cả đoạn, và thời gian nằm trong các pha, thứ mà một phổ biên độ bỏ đi. Một giai điệu ba nốt và cùng giai điệu đó chơi ngược có cùng phổ biên độ. Phổ đồ của @def:fou-spectrogram có được thời gian bằng cách cắt bản ghi thành các đoạn ngắn và lấy một phổ của mỗi đoạn. Cái giá là độ rộng của mỗi vạch: theo @eq:fou-rough-rule, một đoạn dài $t_w$ cho các vạch rộng chừng $1/t_w$, nên thời gian càng sắc thì tần số càng nhoè (@exr:fou-melody).
:::

::: misconception mis:fou-more-samples (Nhiều mẫu hơn luôn cho một phổ mịn hơn)
*Quan niệm.* Lấy mẫu nhanh hơn, hoặc [độn thêm các số không]{.idx key="độn số không"} vào bản ghi để DFT có nhiều điểm hơn, làm cho phổ sắc nét hơn.

*Vì sao có vẻ đúng.* Nhiều mẫu hơn trông như nhiều thông tin hơn, và một DFT với nhiều điểm hơn vẽ ra một đường cong mượt hơn.

*Vật lí.* Theo @eq:fou-bin, các ô cách nhau $\delta f = 1/(N\Delta t)$, và $N\Delta t$ là độ dài của bản ghi. Lấy mẫu nhanh gấp đôi làm $N$ tăng gấp đôi và $\Delta t$ giảm một nửa, nên các ô vẫn ở chỗ cũ. Nó chỉ nâng tần số Nyquist của @def:fou-nyquist. Độn số không đặt thêm điểm lên cùng một đường cong, điều này giúp tìm đỉnh của một đỉnh phổ, nhưng hai vạch gần nhau hơn khoảng $1/t_w$ vẫn cho một đỉnh (@sec:fou-resolution). Một bản ghi dài hơn là cách duy nhất để có một phổ mịn hơn, như phần hai của @lab:fou-voice-spectrum cho thấy.
:::

::: misconception mis:fou-pulse-one-frequency (Một xung sắc có một tần số)
*Quan niệm.* Một tiếng tách, hay một tiếng tích tắc ngắn của đồng hồ, là một sự kiện đơn lẻ. Nó không có âm điệu, nên nó không có tần số nào, hoặc nhiều nhất là một.

*Vì sao có vẻ đúng.* Một xung không lặp lại, nên dường như nó không có chu kì và không có tần số nào đáng kể.

*Vật lí.* Một xung ngắn chứa một dải tần số rộng. Biến đổi của một xung dài $t_w$ trong @eq:fou-rect trải rộng chừng $1/t_w$, nên một tiếng tách \qty{1}{ms} phủ chừng \qty{1}{kHz} hoặc hơn (@ex:fou-click). Đây là quy tắc của @sec:fou-bursts đọc theo chiều ngược lại: xung càng ngắn, phổ của nó càng rộng. Một radar cần một xung sắc thì cần một dải rộng (@sec:fou-radar), và một cái chuông bị gõ ngân ở mọi mode của nó cùng lúc vì cú gõ ngắn.
:::

::: misconception mis:fou-phone-above-nyquist (Điện thoại ghi được âm thanh cao hơn một nửa tần số lấy mẫu của nó)
*Quan niệm.* Một điện thoại lấy mẫu ở \qty{48}{kHz} nghe được một cái còi gọi chó ở \qty{30}{kHz} và cho thấy nó trên phổ, ít nhất là một đỉnh nhỏ.

*Vì sao có vẻ đúng.* Micro chuyển động trong mọi sóng âm, và các mẫu được lấy từ tín hiệu của nó, nên mọi âm thanh hẳn phải để lại một dấu vết nào đó.

*Vật lí.* Một tần số cao hơn tần số Nyquist $f_\mathrm{s}/2$ của @def:fou-nyquist cho cùng các mẫu như một tần số thấp hơn, theo @eq:fou-alias (@sec:fou-nyquist). Vậy một âm đơn ở \qty{30}{kHz} sẽ hiện ra ở \qty{18}{kHz}, không phải ở \qty{30}{kHz}. Mạch âm thanh của điện thoại lọc bỏ âm thanh trên khoảng \qty{20}{kHz} trước khi lấy mẫu, nên cái còi gọi chó không để lại dấu vết nào cả. Cảm biến gia tốc không có bộ lọc như vậy, và nó bị chồng phổ, như @ex:fou-accelerometer cho thấy. Một bánh xe được quay phim ở 24 khung hình một giây có thể trông như quay ngược vì cùng lí do (@fig:fou-wagon-wheel).
:::
