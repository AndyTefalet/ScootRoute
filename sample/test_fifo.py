"""Exercise the queue with controlled jobs and no external services."""

import asyncio
import unittest

from fifo import BoundedFIFO


class QueueTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.queue = BoundedFIFO(concurrency=1, backlog=2)
        self.started = []
        self.finish = asyncio.Event()

    async def job(self, name):
        self.started.append(name)
        await self.finish.wait()
        return name

    async def submit(self, name):
        task = asyncio.create_task(self.queue.run(lambda: self.job(name)))
        await asyncio.sleep(0)  # Let the task start or join the queue.
        return task

    async def finish_jobs(self, *tasks):
        self.finish.set()
        return await asyncio.wait_for(asyncio.gather(*tasks), timeout=2)

    async def test_fifo(self):
        tasks = [await self.submit(name) for name in "ABC"]
        self.assertEqual(self.started, ["A"])
        self.assertEqual(await self.finish_jobs(*tasks), list("ABC"))
        self.assertEqual(self.started, list("ABC"))

    async def test_concurrency_and_overflow(self):
        self.queue = BoundedFIFO(concurrency=2, backlog=1)
        tasks = [await self.submit(name) for name in "ABC"]
        with self.assertRaises(asyncio.QueueFull):
            await asyncio.wait_for(self.queue.run(lambda: self.job("D")), timeout=2)
        self.assertEqual(self.started, ["A", "B"])
        await self.finish_jobs(*tasks)
        self.assertEqual(self.started, list("ABC"))

    async def test_cancel_waiter_frees_queue_space(self):
        first, second, third = [await self.submit(name) for name in "ABC"]
        second.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await second
        fourth = await self.submit("D")
        await self.finish_jobs(first, third, fourth)
        self.assertEqual(self.started, ["A", "C", "D"])

    async def test_cancel_active_job_hands_off_slot(self):
        first, second = [await self.submit(name) for name in "AB"]
        first.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await first
        self.assertEqual(await self.finish_jobs(second), ["B"])

    async def test_cancellation_during_handoff(self):
        first, second, third = [await self.submit(name) for name in "ABC"]
        self.finish.set()
        # A releases the slot before B resumes. Cancel B in that gap.
        asyncio.get_running_loop().call_soon(second.cancel)
        with self.assertRaises(asyncio.CancelledError):
            await second
        await self.finish_jobs(first, third)
        self.assertEqual(self.started, ["A", "C"])

    async def test_failure_releases_slot(self):
        async def fail():
            raise RuntimeError("mock failure")

        self.queue = BoundedFIFO(concurrency=1, backlog=0)
        with self.assertRaises(RuntimeError):
            await self.queue.run(fail)
        self.finish.set()
        self.assertEqual(await self.queue.run(lambda: self.job("A")), "A")
