"use client";

import { useEffect } from "react";
import { useRouter } from "next/navigation";

export default function HomePage() {
  const router = useRouter();

  useEffect(() => {
    const onboarded = window.localStorage.getItem("kiranaai:onboarded") === "1";
    router.replace(onboarded ? "/command-center" : "/onboarding");
  }, [router]);

  return (
    <div className="flex min-h-[60vh] items-center justify-center text-sm text-slate-500">
      Loading KiranaAI…
    </div>
  );
}
