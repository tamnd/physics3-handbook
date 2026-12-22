---
title: Các quan niệm sai
source: content/F4-mathematical-methods-for-physics-ii/02-contour/08-ctr-misconceptions.md
source_hash: "43b75d12"
translator: agent
reviewed_by: ""
---

Sáu ý tưởng sai về tích phân trong mặt phẳng phức và về đáp ứng nhân quả là phổ biến. Mỗi ý tưởng dưới đây đi kèm với bằng chứng chống lại nó.

::: misconception mis:ctr-closed-zero (Một tích phân quanh một đường đi kín luôn bằng không)
Định lí Cauchy đòi hỏi $f$ giải tích trên đường đi và tại mọi điểm bên trong nó (@sec:ctr-paths). Hàm $1/z$ giải tích ở mọi nơi trừ tại $0$, và quanh một đường tròn có tâm ở $0$ tích phân của nó bằng $2\pi i$, với mọi bán kính. Quanh một đường đi kín, tích phân bằng không khi không có cực điểm nào nằm bên trong, và bằng $2\pi i$ nhân tổng các thặng dư bên trong khi có cực điểm nằm bên trong (@sec:ctr-residues). Trong một dòng chảy, cùng tích phân đó cho lưu số và thông lượng của một xoáy hoặc một nguồn nằm bên trong đường đi.
:::

::: misconception mis:ctr-residue-value (Thặng dư là giá trị của hàm tại cực điểm)
Tại một cực điểm hàm không có giá trị; nó tăng không giới hạn. Thặng dư là một hệ số của chuỗi Laurent của hàm, hệ số $a_{-1}$ của $1/(z - z_0)$ (@sec:ctr-laurent). Với $e^{iz}/(z^2 + a^2)$ thặng dư tại $ia$ là $-ie^{-a}/(2a)$, một số hữu hạn, trong khi bản thân hàm là vô cùng tại đó. Hàm $1/(z - 1)^2$ có một cực điểm tại $1$ với thặng dư $0$, và tích phân của nó quanh mọi đường tròn có tâm ở $1$ bằng không.
:::

::: misconception mis:ctr-real-pole (Một cực điểm trên trục thực làm cho một tích phân của vật lí mất ý nghĩa)
Tích phân $\int\chi(\omega')/(\omega' - \omega)\,\mathrm{d}\omega'$ có một cực điểm tại $\omega' = \omega$ trên đường đi, và nếu lấy theo cách thông thường thì nó phân kì. Giá trị chính của nó, trong đó các giá trị lớn ở hai phía của cực điểm triệt tiêu nhau, là hữu hạn, và một nửa đường tròn nhỏ quanh cực điểm thêm vào $i\pi$ nhân thặng dư (@sec:ctr-kramers-kronig). Các hệ thức Kramers-Kronig được tạo ra như vậy. Chẳng hạn, $\mathrm{P}\!\int_0^3\mathrm{d}x/(x - 1) = \ln 2$.
:::

::: misconception mis:ctr-index-above-one (Chiết suất luôn lớn hơn 1)
Chiết suất lớn hơn 1 ở nơi phần lớn sự hấp thụ nằm ở các tần số cao hơn, như với thủy tinh và nước trong vùng khả kiến. Phía trên một vạch hấp thụ, trọng số của @eq:ctr-kk-index âm, và chiết suất có thể giảm xuống dưới 1: môi trường mẫu của @ex:ctr-model-index có $n = 0{,}938376$ tại $2\,\omega_0$, và nước có $n$ gần $0{,}8$ trong vùng tử ngoại xa (@lab:ctr-water-index). Với tia X, ở xa phía trên mọi vạch của một vật liệu, $n = 1 - \omega_\mathrm{p}^2/(2\omega^2)$ hơi nhỏ hơn 1. Khi đó vận tốc pha lớn hơn $c$, nhưng không có tín hiệu nào truyền nhanh hơn $c$.
:::

::: misconception mis:ctr-bend-without-absorbing (Một vật liệu có thể làm lệch ánh sáng mà không hấp thụ nó ở bất kì tần số nào)
Theo @eq:ctr-kk-index, $n - 1$ ở mỗi tần số là một tích phân của $\kappa$ trên mọi tần số (@sec:ctr-kramers-kronig). Nếu $\kappa$ bằng không ở mọi tần số thì $n$ sẽ bằng 1 ở mọi tần số. Một thủy tinh trong suốt trong vùng khả kiến làm lệch ánh sáng vì nó hấp thụ trong vùng tử ngoại và vùng hồng ngoại, và nước làm lệch ánh sáng khả kiến vì sự hấp thụ của nó dưới \qty{0.2}{\mu m} (@lab:ctr-water-index). Trong suốt ở một dải có nghĩa là hấp thụ ở một dải khác.
:::

::: misconception mis:ctr-causality-time (Tính nhân quả chỉ là một tính chất của tín hiệu theo thời gian)
Tính nhân quả nói rằng sự đáp lại với một cú hích bằng không trước cú hích, một mệnh đề về thời gian. Qua @eq:ctr-chi-from-g nó trở thành một mệnh đề về tần số: $\chi(\omega)$ giải tích trong nửa mặt phẳng dưới, và các cực điểm của nó nằm trong nửa mặt phẳng trên (@sec:ctr-response). Nó gắn phần thực và phần ảo của $\chi$ ở mọi tần số với nhau, nên một sự hấp thụ đo được quyết định chiết suất. Một mô hình có $\chi$ với một cực điểm trong nửa mặt phẳng dưới sẽ đáp lại trước khi bị đẩy (@exr:ctr-acausal).
:::
